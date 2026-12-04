Plugin parameter data
#####################

A plugin can declare configuration parameters such as integers, floating-point
values, strings, file names, Boolean values, and enumerations. Users can edit
the values in STK, and STK persists them in the scenario. Parameter data makes
it possible to test different settings without editing the plugin source and
is useful when debugging a model.

Declare parameters
==================

To declare parameter data, implement
:py:class:`~ansys.stk.core.plugins.utplugin.IUtPluginConfiguration`. This
interface defines two methods:

``get_plugin_configuration()``
    Receives an
    :py:class:`~ansys.stk.core.plugins.attrautomation.IAttrBuilder`. Use the
    builder to declare configuration properties and return a scope that
    contains those properties.

``verify_plugin_configuration()``
    Receives an
    :py:class:`~ansys.stk.core.plugins.utplugin.IUtPluginConfigurationVerifyResult`.
    Use this callback to validate parameter values modified by a user and to
    report whether the configuration is valid.

Configuration lifecycle
=======================

When a user selects a plugin in the STK user interface, STK creates the plugin
and determines whether it implements
:py:class:`~ansys.stk.core.plugins.utplugin.IUtPluginConfiguration`. STK does
not call ``init()`` because no computation has started.

After the user applies valid parameter changes, STK stores the values and can
release that plugin instance. When a computation starts, STK creates another
plugin instance and applies the stored parameter values before calling
``init()``. For the complete sequence, see
:ref:`Configuration data lifecycle <configuration-data-lifecycle>`.

.. note::

   The :doc:`site interface <site-interface>` is available only during a
   computation. It is not available when STK creates a plugin solely to read
   or edit its parameter data.
