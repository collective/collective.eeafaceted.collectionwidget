Changelog
=========


2.0.0 (unreleased)
------------------

- Fixed `FacetedDashboardView` failing (`KeyError`) on a request without `HTTP_REFERER`.
  [laulaz]
- Fixed `CollectionWidget.count`: every collection got the count of the collection selected in the request.
  [laulaz]
- A DashboardCollection with an empty query (or no valid index) has no results with a `custom_query`
  either: its number of items was the number of items of the whole site.
  [laulaz]
- The `querybuilderresults` view without the "path" index is registered for the DashboardCollection
  only: with Plone 6, the other Collections were no longer limited to their navigation root.
  [laulaz]
- Complete uninstall profile (also removes the DashboardCollection type and the `enabled` index).
  [laulaz]
- Migrated to Plone 6.2 / Python 3, based on the work started by @fngaha and
  @laulaz on `python3`.
  [fngaha, laulaz, chris-adam]
- Fix py3 errors.
  [fngaha]
- Migrated to Plone 6.2 (Python 3.13); dropped support for Plone < 6.2.
  [chris-adam]
- Widget JS/CSS registered as `faceted.collectionwidget.view`/`.edit` bundles (eea.facetednavigation 16).
  [chris-adam]
- `IWidgetDefaultValue` adapter registered for the widget only: it broke the `++add++` forms on Plone 6.
  [chris-adam]
- The page heading follows the selected collection again with Plone 6.2's plain `h1`.
  [chris-adam]
- DashboardCollection icon registered for the Plone 6 icon resolver (`contenttype/dashboardcollection`):
  the Bootstrap `collection-fill` icon, next to the `collection` icon of the Collection type; the PNG icon is removed.
  [chris-adam]
- Removed the upgrade steps to profile versions 2 and 3.
  [chris-adam]
- Removed the Plone 4 leftovers: the "path" criterion commented out in `DashboardCollection.results`
  (no longer added by `plone.app.contenttypes`), the robot workaround for the missing `sort_on`,
  `ui_plone6.robot` renamed `ui.robot`; README updated (compatibility, installation).
  [chris-adam]
- Added plone.meta configuration (tox, pre-commit, GitHub Actions).
  [chris-adam]
- Switched to PEP 420 native namespace packages.
  [chris-adam]
- Dropped support for Python 3.10.
  [chris-adam]
- Overrides checked against the Plone 6.2 originals: the test fixture adding the default widgets follows
  `add_default_widgets` of `eea.facetednavigation` 17 (no more LinguaPlone check).
  [chris-adam]
- The uninstall profile also resets the roles of the `Add DashboardCollection` permission and removes the
  workflow chain of the DashboardCollection type.
  [chris-adam]
- Removed the Zope 2 product registration (`five:registerPackage`, `initialize`), no longer used.
  [chris-adam]


1.18 (2026-03-03)
-----------------

- Added CSS class on widget terms to style each term based on something else
  than `UID`, generated CSS class contains collection id and parent folder id.
  [gbastien]

1.17 (2024-04-10)
-----------------

- Added `DashboardCollection.brains_results` that will return the result of the
  query as brains, this is used to make the `@@folder_contents` view work for
  `DashboardCollection` in `imio.helpers`.
  [gbastien]

1.16 (2023-07-27)
-----------------

- Use default value if available and if there is no parameter in request
  [mpeeters]
- Fix for Python 3 compatibility
  [mpeeters]


1.15 (2023-07-03)
-----------------

- Ensure that parent can be displayed if `hide_category` is True and without category
  [mpeeters]
- Add `hide_category` option (False by default) to add the possibility to hide category titles
  [mpeeters]


1.14 (2022-01-10)
-----------------

- Fixed `utils.getCurrentCollection`, when `collectionUID` retrieved from
  `facetedQuery` form value, we have a list of values.
  [gbastien]

1.13 (2022-01-03)
-----------------

- Use an alias for `__call__` methods that use `ram.cache` in `vocabulary.py`
  this way, the key generated for the `ram.cache` storage is different.
  [gbastien]

1.12 (2021-12-06)
-----------------

- Added `ram.cache` for `CollectionCategoryVocabulary` to avoid query at each
  request as query is using a `sort_on=getObjPositionInParent` which is very slow.
  [gbastien]
- Override `DashboardCollection` query computation that by default in
  `plone.app.contenttypes` and `plone.app.querystring` will arbitrary add a `path`
  index in the query, and again, the `path` index is very slow and just not necessary.
  [gbastien]
- Use unrestricted catalog query when possible.
  [gbastien]
- Optimized the catalog query that compute the `number_of_items` counters.
  [gbastien]

1.11 (2020-05-28)
-----------------

- Added `real_context` parameter to `CollectionVocabulary`.
  [sgeulette]
- Use `ITALCondition` behavior to evaluate the `tal_condition` expression so
  `ITALCondition.complete_extra_expr_ctx` is taken into account.
  [gbastien]

1.10 (2019-09-12)
-----------------

- Invalidate `collective.eeafaceted.collectionwidget.cachedcollectionvocabulary`
  if `portal_url` changed, this can be the case when application is accessed
  by same user from different URi.
  [gbastien]

1.9 (2019-08-23)
----------------

- Added parameter `raise_on_error=True` to `utils._get_criterion` so it will
  return `None` in case passed context is not a faceted context instead
  raising an error.
  [gbastien]

1.8 (2019-08-13)
----------------

- Do not store the collection object in `term.value` of vocabulary
  `CollectionVocabulary` because it can be ram cached
  (in `CachedCollectionVocabulary` for example) and ram caching methods
  returning objects is a bad idea.
  [gbastien]
- Added `caching=True` parameter to `utils.getCurrentCollection` so it is
  computed one time by request for a given `faceted_context`.
  [gbastien]

1.7 (2019-03-28)
----------------

- Added parameter RenderTermView.compute_count_on_init, True by default that
  will do the collections count be computed when the widget is rendered. This
  makes it possible to disable it.
  [gbastien]
- Fix an issue with the widget used in combination with collective.solr
  [mpeeters]
- In `utils._updateDefaultCollectionFor` use `ICriteria.edit` to change value
  as it handles persistence instead doing it ourselves.
  After value is changed, trigger `FacetedGlobalSettingsChangedEvent`.
  [gbastien]

1.6 (2019-01-03)
----------------

- Avoid error when deleting site.
  [sgeulette]
- Factorized code called in `widget.__call__` in `widget._initialize_widget`
  method so it is easy to call from outside.
  [gbastien]

1.5 (2018-12-18)
----------------

- Temporary fix to not crash in `KeptCriteria` adapter when managing daterange
  widget.  For now, if index is a `DateIndex` and values is a `list`,
  we do not keep criteria for it.
  [gbastien]

1.4 (2018-11-29)
----------------

- Migrate IFacetedNavigable criteria, replacing old vocabulary by
  `cachedcollectionvocabulary`.
  [sgeulette]
- Added method `RenderCategoryView._get_category_template` to formalize how to
  get template used to display a term category.
  [gbastien]

1.3 (2018-11-20)
----------------

- Removed AT Collection creation from tests as it is not used and it fails
  because of a bug in plone.api==1.8.4.
  See https://github.com/plone/plone.api/pull/414
  [gbastien]
- Define a `csscompilation` name for collection widget own CSS resource.
  Do redefine as little as possible when including widget view/edit css/js into
  eea.facetednavigation existing bundles.
  [gbastien]
- Moved CachedCollectionVocabulary from imio.dashboard, now named
  `collective.eeafaceted.collectionwidget.cachedcollectionvocabulary`.
  Moved dashboard collection related events.
  [sgeulette]

1.2 (2018-09-04)
----------------

- Added translations for `Enabled?`.
  [gbastien]

1.1 (2018-06-22)
----------------

- Corrected bad release, include last code.
  [gbastien]

1.0 (2018-06-20)
----------------

- Make widget compatible with `eea.facetednavigation >= 10.0`.
  This makes it no more compatible with older version.
  [gbastien]
- Make package installable on both Plone4 and Plone5.
  [gbastien]
- Rely on `plone.app.contenttypes` instead `plone.app.collection`.
  [gbastien]
- Do not break to display the facetednavigation_view if no collection widget
  defined, it is the case when just enabling the faceted navigation on a new
  folder.
  [gbastien]
- Added field `enabled` (default=True) on a DashboardCollection make it possible
  to disable it so it is no more displayed in the collection widget (portlet).
  We specifically do not use a workflow for DashboardCollection.
  [gbastien]

0.9 (2018-05-25)
----------------

- Moved here some methods from imio.dashboard:
  _get_criterion, getCollectionLinkCriterion, getCurrentCollection
  [sgeulette]
- facetednavigation_view override to manage default collection widget redirection
  [sgeulette]
- Added portal attribute on category view.
  [sgeulette]

0.8 (2018-05-03)
----------------

- Fix wrong release version 0.7.
  [gbastien]

0.7 (2018-05-03)
----------------

- Removed useless parameter `query` from `CollectionVocabulary.__call__`.
  [gbastien]
- Use `zope.globalrequest.getRequest` and not `context.REQUEST`
  to get the REQUEST.
  [gbastien]

0.6 (2016-12-07)
----------------

- Add an option force_redirect_to in CollectionVocabulary to force generating
  no_redirect=1 urls for all collections.
  [vincentfretin]

- Don't modify the title of the page if the h1 has class dontupdate.
  [vincentfretin]

- Fix bug with DateTime in kept_criteria_as_json.
  [cedricmessiant]


0.5 (2016-05-13)
----------------

- Added plone.app.collection as a real dependency, this way it is present
  and we make sure that the profile is installed.
  [gbastien]


0.4 (2016-03-29)
----------------

- Adapted tests for eea.facetednavigation 8.8, moved to the collective,
  prepare for release on pypi.python.org.
  [gbastien]


0.3 (2016-03-03)
----------------

- Display number of collection items in the term view. Override
  display_number_of_items method if you want to alter this behaviour.
  [cedricmessiant]


0.2 (2015-09-03)
----------------

- The context for @@render_collection_widget_category is now the category
  (folder) and the context for @@render_collection_widget_term is the
  collection. (closes #11677)
  [vincentfretin]

- When generating link to sub faceted, make sure every default values are
  correctly initialized, especially value of the Collection widget for which
  the id could be different than current faceted Collection widget id
  [gbastien]

- If we use functionality of sub folders where faceted navigation is enabled,
  and the default collection is on one of these subfolders, do not redirect to
  this default collection if we use the 'folder_contents' of the root folder or
  user is systematically redirected to the subfolder and it is not possible
  anymore to access on the root folder
  [gbastien]

- Added portal_url attribute in RenderCategoryView
  [sgeulette]

0.1 (2015-07-14)
----------------

- Initial release.
  [IMIO]
