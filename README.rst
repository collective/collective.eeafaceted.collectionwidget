
.. image:: https://github.com/collective/collective.eeafaceted.collectionwidget/actions/workflows/meta.yml/badge.svg?branch=master
    :target: https://github.com/collective/collective.eeafaceted.collectionwidget/actions/workflows/meta.yml



==========================================================================
collective.eeafaceted.collectionwidget
==========================================================================

Package adding a widget for eea.facetednavigation that list collections as base searches

* `Source code @ GitHub <https://github.com/collective/collective.eeafaceted.collectionwidget>`_
* `Continuous Integration @ GitHub Actions <https://github.com/collective/collective.eeafaceted.collectionwidget/actions>`_

How it works
============

Once installed, a new widget `Collection Link` is available while configuring the faceted navigation.
If you add Collections to a folder on which faceted navigation is enabled, the widget will display
the found Collections and use it as base searches.
A special content DashboardCollection is also provided, it is based on the Collection but adds :

- An extra field showNumberOfItems, making it possible to display the counter on a per DashboardCollection basis;
- The 'TAL condition' behavior that adds a field into which defining a TAL expression that will make it possible to hide or show a Collection in the widget.

Installation
============

Add ``collective.eeafaceted.collectionwidget`` to the dependencies of your project (``requirements.txt``,
``setup.py`` or the eggs of your buildout), restart Plone, then install it using the Add-ons control panel.

Configuration
=============

All that is necessary when adding this kind of widget in a faceted navigation is to enter a name for the displayed widget and to select the vocabulary `collective.eeafaceted.collectionwidget.collectionvocabulary`.  It will automatically display the Collections contained in the folder the faceted navigation is configured on.  It is also possible to group Collections by category, to do so, instead of adding the Collections directly in the folder, you can create a subfolder that will contain the Collections.

Compatibility
=============

Version 2.x supports Plone 6.2 (Classic UI) on Python 3.11 to 3.14 and requires `eea.facetednavigation` >= 16.0.
For older Plone versions, use a version of `collective.eeafaceted.collectionwidget` < 2.0.

