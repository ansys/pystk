Site interface
##############

Site interfaces represent services that STK makes available to a plugin. The
base :py:class:`~ansys.stk.core.plugins.utplugin.IUtPluginSite` interface lets
a plugin obtain the site name and write messages to the STK Message Viewer.
STK provides two specialized site interfaces:

- :py:class:`~ansys.stk.core.plugins.stkplugin.ISTKPluginSite` is provided to
  plugins other than Astrogator plugins.
- :py:class:`~ansys.stk.core.plugins.stkplugin.IGatorPluginSite` is provided
  to Astrogator plugins.

.. important::

   A site interface is valid only during the computation. After STK calls the
   plugin's ``free()`` method, the site is no longer valid. Release references
   to the site and to objects obtained from it during ``free()``.

Obtain Vector Geometry Tool objects
===================================

The ``vector_tool_provider`` property of
:py:class:`~ansys.stk.core.plugins.stkplugin.ISTKPluginSite` and
:py:class:`~ansys.stk.core.plugins.stkplugin.IGatorPluginSite` lets a plugin
request Vector Geometry Tool components. These components include angles,
axes, planes, points, systems, and vectors.

During a plugin callback, the requested component can be evaluated at the
current time or at another requested time. This provides access to ephemeris
and attitude information for objects in the scenario.

Obtain Calculation Tool objects
===============================

The ``calc_tool_provider`` property of
:py:class:`~ansys.stk.core.plugins.stkplugin.ISTKPluginSite` and
:py:class:`~ansys.stk.core.plugins.stkplugin.IGatorPluginSite` lets a plugin
request Calculation Tool components. These components include parameter sets,
parameter sets with rates, scalars, and scalars with rates.

During a plugin callback, a requested component can be evaluated at the
current time or at another requested time.

Obtain Astrogator calculation objects
=====================================

The ``gator_provider`` property of
:py:class:`~ansys.stk.core.plugins.stkplugin.IGatorPluginSite` provides an
:py:class:`~ansys.stk.core.plugins.gatorplugin.IGatorPluginProvider`. Use this
provider to configure a calculation object from the Astrogator Component
Browser and evaluate it at the current time.

Use the STK object model
========================

The ``stk_root_object`` property of
:py:class:`~ansys.stk.core.plugins.stkplugin.ISTKPluginSite` and
:py:class:`~ansys.stk.core.plugins.stkplugin.IGatorPluginSite` provides the
root of the STK object model. Use the root to read the current properties of
objects in the scenario.

Most operations that change the scenario are restricted while a computation
is using a plugin. This prevents an object-model action from invalidating the
computation. For example, a plugin cannot close the current scenario. The
permitted changes include:

- Changing unit preferences to obtain values in the required units.
- Using conversion utilities.
- Changing the short and long descriptions of STK objects.

Changes made through a root obtained from the site are isolated to that root
where supported by the object model.
