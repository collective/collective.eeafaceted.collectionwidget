"""Setup/installation tests for this package."""

from collective.eeafaceted.collectionwidget.browser.views import QueryBuilder
from collective.eeafaceted.collectionwidget.testing.testcase import IntegrationTestCase
from DateTime import DateTime
from plone import api
from plone.app.contenttypes.behaviors.collection import ICollection
from plone.base.interfaces import INavigationRoot
from zope.component import getMultiAdapter
from zope.interface import alsoProvides


class TestDashboardCollection(IntegrationTestCase):
    """Test the DashboardCollection content type."""

    def setUp(self):
        """Custom shared utility setup for tests."""
        self.portal = self.layer["portal"]
        self.dashboardcollection = api.content.create(
            id="dc1",
            type="DashboardCollection",
            title="Dashboard collection 1",
            container=self.portal,
        )

    def test_displayCatalogQuery(self):
        """This will display a readable version of the catalog query."""
        self.dashboardcollection.query = [
            {
                "i": "portal_type",
                "o": "plone.app.querystring.operation.selection.is",
                "v": [
                    "Folder",
                ],
            },
        ]
        self.assertEqual(
            self.dashboardcollection.displayCatalogQuery(),
            {"portal_type": {"query": ["Folder"]}},
        )

    def test_brains_results(self):
        """Catalog brains of the query, sorted on creation date (the collection sort_on is not used)."""
        self.portal.folder.creation_date = DateTime("2010/01/01")
        self.portal.folder.reindexObject(idxs=["created"])
        self.portal.folder2.creation_date = DateTime("2000/01/01")
        self.portal.folder2.reindexObject(idxs=["created"])
        self.dashboardcollection.query = [
            {
                "i": "portal_type",
                "o": "plone.app.querystring.operation.selection.is",
                "v": ["Folder"],
            },
        ]
        self.dashboardcollection.sort_on = "sortable_title"
        self.assertEqual(
            [b.getId for b in self.dashboardcollection.brains_results()],
            ["folder2", "folder"],
        )

    def test_results(self):
        """Unlike a Collection, results are not limited to the navigation root."""
        folder = self.portal.folder
        alsoProvides(folder, INavigationRoot)
        dc = api.content.create(
            id="dc2",
            type="DashboardCollection",
            title="Dashboard collection 2",
            container=folder,
            query=[
                {
                    "i": "portal_type",
                    "o": "plone.app.querystring.operation.selection.is",
                    "v": ["Folder"],
                }
            ],
            sort_on="id",
            sort_reversed=False,
        )
        self.assertEqual(
            [b.getId for b in dc.results(batch=False, brains=True)],
            ["folder", "folder2"],
        )
        # batched content listing by default, sort_reversed and custom_query are used
        dc.sort_reversed = True
        results = dc.results(b_size=1)
        self.assertEqual(results.sequence_length, 2)
        self.assertEqual([item.getId() for item in results], ["folder2"])
        self.assertEqual(
            [
                b.getId
                for b in dc.results(brains=True, custom_query={"getId": "folder"})
            ],
            ["folder"],
        )

    def test_results_of_a_collection(self):
        """A Collection stays limited to its navigation root: the querybuilderresults
        view without "path" is registered for the DashboardCollection only."""
        folder = self.portal.folder
        alsoProvides(folder, INavigationRoot)
        query = [
            {
                "i": "portal_type",
                "o": "plone.app.querystring.operation.selection.is",
                "v": ["Folder"],
            }
        ]
        collection = api.content.create(
            id="collection",
            type="Collection",
            title="Collection",
            container=folder,
            query=query,
            sort_on="id",
        )
        dc = api.content.create(
            id="dc2",
            type="DashboardCollection",
            title="Dashboard collection 2",
            container=folder,
            query=query,
            sort_on="id",
            sort_reversed=False,
        )
        request = self.layer["request"]
        self.assertNotIsInstance(
            getMultiAdapter((collection, request), name="querybuilderresults"),
            QueryBuilder,
        )
        self.assertIsInstance(
            getMultiAdapter((dc, request), name="querybuilderresults"), QueryBuilder
        )
        self.assertNotIsInstance(
            getMultiAdapter((folder, request), name="querybuilderresults"),
            QueryBuilder,
        )
        # folder2 is outside the navigation root
        self.assertEqual(
            [
                b.getId
                for b in ICollection(collection).results(batch=False, brains=True)
            ],
            ["folder"],
        )
        self.assertEqual(
            [b.getId for b in dc.results(batch=False, brains=True)],
            ["folder", "folder2"],
        )
