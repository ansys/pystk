Plugin use example
##################

Solar radiation pressure modeling for TDRS spacecraft
======================================================

Tracking and Data Relay Satellite (TDRS) spacecraft are geosynchronous
communications satellites. A TDRS spacecraft has a large solar array that
nominally points toward the apparent position of the Sun and smaller antennas
that nominally point toward Earth. The main spacecraft body does not follow
either pointing requirement.

Solar radiation pressure is a significant force perturbation when numerically
propagating a TDRS orbit. The generic HPOP solar-radiation-pressure model uses
a constant exposed area, represented by an area-to-mass ratio. This model is
sufficient for many analyses. Higher-fidelity analyses, such as orbit
determination, can require a time-varying area because different spacecraft
appendages have different pointing requirements.

Implement the higher-fidelity computation with an HPOP force-model plugin
based on :py:class:`~ansys.stk.core.plugins.hpopplugin.IAsHpopPlugin`. The
plugin can replace only the solar-radiation-pressure portion of the force model
while retaining the other HPOP capabilities. The implementation can then be
updated as the spacecraft model improves without requiring a change to HPOP.

How the plugin fits into HPOP
=============================

Numerical ephemeris propagation combines a numerical integrator, an
environmental force model, coordinate transformations, planetary ephemerides,
and other components. The force model itself contains independent
contributions such as gravity, solid and ocean tides, drag, solar radiation
pressure, and relativistic effects. These contributions can require further
calculations of atmospheric density, solar intensity, and related quantities.

For a TDRS spacecraft, the generic models can remain in place while the plugin
customizes only the solar-radiation-pressure calculation. Such a model can
account for the attitude of the appendages and for specular and diffuse
reflectivity. The plugin participates in the normal HPOP
:doc:`component lifecycle <component-lifecycle>` and receives the inputs and
outputs exposed by the HPOP evaluation result interface.
