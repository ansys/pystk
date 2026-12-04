Access constraint plugin lifecycle
##################################

STK uses access constraints in two ways:

- As visibility constraints when computing access intervals. Tools that
  compute these intervals include Access, Chains, Deck Access, Coverage,
  targeted sensors, targeted vehicle attitude, and display times.
- As metrics that characterize an analysis. For example, the Report and Graph
  Manager can report constraint data, and Coverage can use an access
  constraint as a figure-of-merit metric.

Many constraints require configuration data. A minimum/maximum constraint
requires a minimum or maximum value, a lighting constraint requires a lighting
condition, and an object-exclusion constraint requires an STK object and an
exclusion angle. An access constraint therefore pairs a computational
algorithm with the configuration data required by that algorithm.

STK combines the algorithm and its configured data during ``pre_compute()``.
The resulting active constraint component is initialized with its
configuration and with data about the two objects in the access computation.
STK then calls ``evaluate()`` to compute the metric. Depending on the tool,
that metric can drive event detection or can be reported as a characteristic
of the analysis. When the tool no longer needs the constraint, STK deactivates
it during ``post_compute()``.

Computational lifecycle
=======================

The computational lifecycle of an access constraint plugin is:

1. STK creates an instance of the Python plugin class.
2. If the plugin supports
   :py:class:`~ansys.stk.core.plugins.utplugin.IUtPluginConfiguration`, STK:

   a. Calls ``get_plugin_configuration()``.
   b. Obtains the properties of the declared configuration data.
   c. Applies any configuration data previously specified for the constraint.

3. STK calls ``init()``.
4. STK calls ``pre_compute()``.
5. STK calls ``evaluate()`` as often as needed.
6. STK calls ``post_compute()``.
7. STK calls ``free()``.
8. STK releases the plugin instance.

.. _configuration-data-lifecycle:

Configuration data lifecycle
============================

STK can create a plugin instance only to display or edit its configuration,
such as on the plugin constraints panel. That instance has this lifecycle:

1. STK creates an instance of the Python plugin class.
2. If the plugin supports
   :py:class:`~ansys.stk.core.plugins.utplugin.IUtPluginConfiguration`, STK:

   a. Calls ``get_plugin_configuration()``.
   b. Obtains the properties of the declared configuration data.
   c. Calls ``verify_plugin_configuration()`` after parameters are modified.
   d. Applies the associated properties when the settings are valid.
   e. Calls ``get_plugin_configuration()`` again so that STK can store the
      configuration without retaining the plugin instance.

3. STK releases the plugin instance.

.. important::

   STK can create and release an access constraint plugin many times. Do not
   assume that one plugin instance exists for the lifetime of the STK process.

Visibility constraint considerations
====================================

An access constraint applies to a pair of STK objects. Some constraints can be
registered for either object in the pair. If both objects activate the same
plugin constraint, STK creates two plugin instances because the instances can
have different configuration data. The base and target designations are
reversed for the second instance.

After STK creates a plugin for a particular base-target pairing, it calls that
instance only for that pairing. STK creates a different instance for another
pairing or for the reverse base-target designation.

For Coverage, if the grid instance uses an access constraint plugin, STK
creates a separate plugin component for each applicable asset. The grid
instance is the base, and each asset registered as an applicable target is the
target. Use
:py:class:`~ansys.stk.core.plugins.accessconstraintplugin.IAccessConstraintPluginObjectDescriptor`
to identify the base and target objects used by an instance.

When computing visibility intervals, STK activates the complete collection of
applicable constraints before it evaluates any constraint. It calls ``init()``
and ``pre_compute()`` on each constraint first. After visibility processing,
STK calls ``post_compute()`` and ``free()`` on each constraint and then
releases the instances.

It is possible for visibility processing to determine that no intervals exist
before a particular constraint is evaluated. Consequently,
``pre_compute()`` and ``post_compute()`` can be called even when
``evaluate()`` is never called. If both objects activate the plugin
constraint, STK calls ``pre_compute()`` on both instances before calling
``evaluate()`` on either instance.

Figure-of-merit considerations
==============================

The general lifecycle also applies when an access constraint supplies a
figure-of-merit metric. However, each animation time step for a Coverage
figure of merit causes a complete plugin lifecycle:

1. STK creates a plugin instance for the grid instance as the base and for
   each applicable asset as the target.
2. STK calls ``init()`` and ``pre_compute()`` on each instance.
3. For every grid point, STK calls ``evaluate()`` on each applicable instance.
4. STK calls ``post_compute()`` and ``free()`` on each instance.
5. STK releases each instance.

Because STK creates and releases the instances at every time step, an instance
cannot retain information from one animation time step to the next. Avoid
input/output operations such as file logging in frequently called callbacks
when animation performance is important.
