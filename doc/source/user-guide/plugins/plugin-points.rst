Plugin points
#############

A plugin point determines where custom Python behavior participates in an STK
computation. The following table lists the plugin points described in this
guide and the primary PySTK interface for each point.

.. list-table::
   :widths: 22 34 44
   :header-rows: 1

   * - Plugin
     - Primary interface
     - Description
   * - Access constraint
     - :py:class:`~ansys.stk.core.plugins.accessconstraintplugin.IAccessConstraintPlugin`
     - Implements a custom access-constraint metric for determining visibility
       intervals and for use as a Coverage figure of merit.
   * - Astrogator engine model
     - :py:class:`~ansys.stk.core.plugins.propagator.IGatorPluginEngineModel`
     - Models engine thrust, mass flow rate, and specific impulse.
   * - Equation-of-motion function
     - :py:class:`~ansys.stk.core.plugins.hpopplugin.IAsEOMFuncPlugin`
     - Adds equations of motion with user variables and customizes the force
       model used by Astrogator numerical propagation.
   * - HPOP force model
     - :py:class:`~ansys.stk.core.plugins.hpopplugin.IAsHpopPlugin`
     - Customizes the force model used by HPOP and Astrogator numerical
       propagation.
   * - Solar-pressure light reflection
     - :py:class:`~ansys.stk.core.plugins.hpopplugin.IAsLightReflectionPlugin`
     - Customizes the solar-pressure force model used to propagate a satellite
       trajectory.
   * - Drag model
     - :py:class:`~ansys.stk.core.plugins.hpopplugin.IAsDragModelPlugin`
     - Customizes the drag force model used to propagate a satellite
       trajectory.
   * - Astrogator attitude controller
     - :py:class:`~ansys.stk.core.plugins.propagator.IGatorPluginAttitudeCtrl`
     - Customizes the attitude of an engine or thruster set, such as by
       implementing an engine steering law.
   * - Astrogator search
     - :py:class:`~ansys.stk.core.plugins.searchplugin.IPluginSearch`
     - Implements a custom search algorithm for an Astrogator target sequence.
   * - Radar clutter geometry
     - :py:class:`~ansys.stk.core.plugins.stkradarplugin.ISTKRadarClutterGeometryPlugin`
     - Creates a collection of radar clutter patches.
   * - Radar clutter map
     - :py:class:`~ansys.stk.core.plugins.stkradarplugin.ISTKRadarClutterMapPlugin`
     - Modifies the power of an incoming signal by the clutter coefficient of a
       patch.
   * - Radar cross section
     - :py:class:`~ansys.stk.core.plugins.stkradarplugin.ISTKRadarRcsPlugin`
     - Computes aspect-dependent radar cross section for incident and reflected
       body-frame vectors.
   * - Communications and radar absorption loss
     - :py:class:`~ansys.stk.core.plugins.commrdrplugin.ISTKCommRdrAbsorptionLossPlugin`
     - Implements a custom absorption-loss model.
   * - Communications and radar noise temperature
     - :py:class:`~ansys.stk.core.plugins.commrdrplugin.ISTKCommRdrNoiseTempPlugin`
     - Implements a custom noise-temperature model.
   * - Vector Geometry Tool vector
     - :py:class:`~ansys.stk.core.plugins.crdnplugin.IVectorGeometryToolVectorPlugin`
     - Implements a custom Vector Geometry Tool vector component.
   * - Vector Geometry Tool point
     - :py:class:`~ansys.stk.core.plugins.crdnplugin.IVectorGeometryToolPointPlugin`
     - Implements a custom Vector Geometry Tool point component.
   * - Vector Geometry Tool axes
     - :py:class:`~ansys.stk.core.plugins.crdnplugin.IVectorGeometryToolAxesPlugin`
     - Implements a custom Vector Geometry Tool axes component.
   * - Calculation Tool scalar
     - :py:class:`~ansys.stk.core.plugins.crdnplugin.ICalculationToolScalarPlugin`
     - Implements a custom Calculation Tool scalar component.
   * - Ephemeris file reader
     - :py:class:`~ansys.stk.core.plugins.asplugin.IAsEphemFileReaderPlugin`
     - Implements a custom ephemeris file reader for the STK External
       propagator.

The interfaces passed to these plugins expose additional result, registration,
and data objects. See :doc:`key-interfaces` for how those interfaces
participate in a plugin implementation.
