RefractionModelSCFMethod
========================

.. py:class:: ansys.stk.core.stkobjects.RefractionModelSCFMethod

   SCF Method.

.. py:currentmodule:: RefractionModelSCFMethod

Overview
--------

.. tab-set::

    .. tab-item:: Properties

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.RefractionModelSCFMethod.atmosphere_altitude`
              - Do not use this property, as it is deprecated. Altitude of the atmosphere. Used to compute the knee bend point of the refracted path. Value is in meters.
            * - :py:attr:`~ansys.stk.core.stkobjects.RefractionModelSCFMethod.atmosphere_altitude2`
              - Altitude of the atmosphere. Used to compute the knee bend point of the refracted path. Uses Distance Dimension.
            * - :py:attr:`~ansys.stk.core.stkobjects.RefractionModelSCFMethod.ceiling`
              - Do not use this property, as it is deprecated. Refraction will be ignored if object altitude is higher than the ceiling. Value is in meters.
            * - :py:attr:`~ansys.stk.core.stkobjects.RefractionModelSCFMethod.ceiling2`
              - Refraction will be ignored if object altitude is higher than the ceiling. Uses Distance Dimension.
            * - :py:attr:`~ansys.stk.core.stkobjects.RefractionModelSCFMethod.coefficients`
              - Get the polynomial coefficients.
            * - :py:attr:`~ansys.stk.core.stkobjects.RefractionModelSCFMethod.knee_bend_factor`
              - Used to compute the distance to the knee bend point of the refracted path. Dimensionless.
            * - :py:attr:`~ansys.stk.core.stkobjects.RefractionModelSCFMethod.min_target_altitude2`
              - Minimum altitude of target for which the refraction will be computed unless extrapolation is used. Uses Distance Dimension.
            * - :py:attr:`~ansys.stk.core.stkobjects.RefractionModelSCFMethod.minimum_target_altitude`
              - Do not use this property, as it is deprecated. Minimum altitude of target for which the refraction will be computed unless extrapolation is used. Value is in meters.
            * - :py:attr:`~ansys.stk.core.stkobjects.RefractionModelSCFMethod.refraction_index`
              - Index of refraction at the surface. Dimensionless.
            * - :py:attr:`~ansys.stk.core.stkobjects.RefractionModelSCFMethod.use_extrapolation`
              - Flag controls whether extrapolation is used past the minimum target altitude.
            * - :py:attr:`~ansys.stk.core.stkobjects.RefractionModelSCFMethod.use_refraction_index`
              - Flag controls whether a constant refraction index is used or the refraction polynomial fit.


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkobjects import RefractionModelSCFMethod


Property detail
---------------

.. py:property:: atmosphere_altitude
    :canonical: ansys.stk.core.stkobjects.RefractionModelSCFMethod.atmosphere_altitude
    :type: float

    Do not use this property, as it is deprecated. Altitude of the atmosphere. Used to compute the knee bend point of the refracted path. Value is in meters.

.. py:property:: atmosphere_altitude2
    :canonical: ansys.stk.core.stkobjects.RefractionModelSCFMethod.atmosphere_altitude2
    :type: float

    Altitude of the atmosphere. Used to compute the knee bend point of the refracted path. Uses Distance Dimension.

.. py:property:: ceiling
    :canonical: ansys.stk.core.stkobjects.RefractionModelSCFMethod.ceiling
    :type: float

    Do not use this property, as it is deprecated. Refraction will be ignored if object altitude is higher than the ceiling. Value is in meters.

.. py:property:: ceiling2
    :canonical: ansys.stk.core.stkobjects.RefractionModelSCFMethod.ceiling2
    :type: float

    Refraction will be ignored if object altitude is higher than the ceiling. Uses Distance Dimension.

.. py:property:: coefficients
    :canonical: ansys.stk.core.stkobjects.RefractionModelSCFMethod.coefficients
    :type: RefractionCoefficients

    Get the polynomial coefficients.

.. py:property:: knee_bend_factor
    :canonical: ansys.stk.core.stkobjects.RefractionModelSCFMethod.knee_bend_factor
    :type: float

    Used to compute the distance to the knee bend point of the refracted path. Dimensionless.

.. py:property:: min_target_altitude2
    :canonical: ansys.stk.core.stkobjects.RefractionModelSCFMethod.min_target_altitude2
    :type: float

    Minimum altitude of target for which the refraction will be computed unless extrapolation is used. Uses Distance Dimension.

.. py:property:: minimum_target_altitude
    :canonical: ansys.stk.core.stkobjects.RefractionModelSCFMethod.minimum_target_altitude
    :type: float

    Do not use this property, as it is deprecated. Minimum altitude of target for which the refraction will be computed unless extrapolation is used. Value is in meters.

.. py:property:: refraction_index
    :canonical: ansys.stk.core.stkobjects.RefractionModelSCFMethod.refraction_index
    :type: float

    Index of refraction at the surface. Dimensionless.

.. py:property:: use_extrapolation
    :canonical: ansys.stk.core.stkobjects.RefractionModelSCFMethod.use_extrapolation
    :type: bool

    Flag controls whether extrapolation is used past the minimum target altitude.

.. py:property:: use_refraction_index
    :canonical: ansys.stk.core.stkobjects.RefractionModelSCFMethod.use_refraction_index
    :type: bool

    Flag controls whether a constant refraction index is used or the refraction polynomial fit.


