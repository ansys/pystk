AccessConstraintNoiseTemperature
================================

.. py:class:: ansys.stk.core.stkobjects.AccessConstraintNoiseTemperature

   Bases: :py:class:`~ansys.stk.core.stkobjects.IAccessConstraintMinMaxBase`, :py:class:`~ansys.stk.core.stkobjects.IAccessConstraint`, :py:class:`~ansys.stk.core.stkobjects.IAccessConstraint2`

   Class defining the System Noise Temperature constraint.

.. py:currentmodule:: AccessConstraintNoiseTemperature

Overview
--------

.. tab-set::

    .. tab-item:: Properties

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.AccessConstraintNoiseTemperature.atmosphere`
              - Use Atmosphere.
            * - :py:attr:`~ansys.stk.core.stkobjects.AccessConstraintNoiseTemperature.clouds_fog`
              - Clouds and Fog.
            * - :py:attr:`~ansys.stk.core.stkobjects.AccessConstraintNoiseTemperature.cosmic_background`
              - Use Cosmic Background.
            * - :py:attr:`~ansys.stk.core.stkobjects.AccessConstraintNoiseTemperature.earth`
              - Use Earth.
            * - :py:attr:`~ansys.stk.core.stkobjects.AccessConstraintNoiseTemperature.external`
              - External.
            * - :py:attr:`~ansys.stk.core.stkobjects.AccessConstraintNoiseTemperature.ionospheric_fading`
              - Ionospheric Fading.
            * - :py:attr:`~ansys.stk.core.stkobjects.AccessConstraintNoiseTemperature.method`
              - Computation Method.
            * - :py:attr:`~ansys.stk.core.stkobjects.AccessConstraintNoiseTemperature.plugin`
              - Use User-Supplied Plugin.
            * - :py:attr:`~ansys.stk.core.stkobjects.AccessConstraintNoiseTemperature.rain`
              - Use Rain.
            * - :py:attr:`~ansys.stk.core.stkobjects.AccessConstraintNoiseTemperature.sun`
              - Use Sun.
            * - :py:attr:`~ansys.stk.core.stkobjects.AccessConstraintNoiseTemperature.tropospheric_scintillation`
              - Troposhperic Scintillation.
            * - :py:attr:`~ansys.stk.core.stkobjects.AccessConstraintNoiseTemperature.urban_terrestrial`
              - Use Urban Terrestrial.


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkobjects import AccessConstraintNoiseTemperature


Property detail
---------------

.. py:property:: atmosphere
    :canonical: ansys.stk.core.stkobjects.AccessConstraintNoiseTemperature.atmosphere
    :type: bool

    Use Atmosphere.

.. py:property:: clouds_fog
    :canonical: ansys.stk.core.stkobjects.AccessConstraintNoiseTemperature.clouds_fog
    :type: bool

    Clouds and Fog.

.. py:property:: cosmic_background
    :canonical: ansys.stk.core.stkobjects.AccessConstraintNoiseTemperature.cosmic_background
    :type: bool

    Use Cosmic Background.

.. py:property:: earth
    :canonical: ansys.stk.core.stkobjects.AccessConstraintNoiseTemperature.earth
    :type: bool

    Use Earth.

.. py:property:: external
    :canonical: ansys.stk.core.stkobjects.AccessConstraintNoiseTemperature.external
    :type: bool

    External.

.. py:property:: ionospheric_fading
    :canonical: ansys.stk.core.stkobjects.AccessConstraintNoiseTemperature.ionospheric_fading
    :type: bool

    Ionospheric Fading.

.. py:property:: method
    :canonical: ansys.stk.core.stkobjects.AccessConstraintNoiseTemperature.method
    :type: NoiseTemperatureMethod

    Computation Method.

.. py:property:: plugin
    :canonical: ansys.stk.core.stkobjects.AccessConstraintNoiseTemperature.plugin
    :type: bool

    Use User-Supplied Plugin.

.. py:property:: rain
    :canonical: ansys.stk.core.stkobjects.AccessConstraintNoiseTemperature.rain
    :type: bool

    Use Rain.

.. py:property:: sun
    :canonical: ansys.stk.core.stkobjects.AccessConstraintNoiseTemperature.sun
    :type: bool

    Use Sun.

.. py:property:: tropospheric_scintillation
    :canonical: ansys.stk.core.stkobjects.AccessConstraintNoiseTemperature.tropospheric_scintillation
    :type: bool

    Troposhperic Scintillation.

.. py:property:: urban_terrestrial
    :canonical: ansys.stk.core.stkobjects.AccessConstraintNoiseTemperature.urban_terrestrial
    :type: bool

    Use Urban Terrestrial.


