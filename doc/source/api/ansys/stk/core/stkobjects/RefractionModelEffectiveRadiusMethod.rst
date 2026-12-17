RefractionModelEffectiveRadiusMethod
====================================

.. py:class:: ansys.stk.core.stkobjects.RefractionModelEffectiveRadiusMethod

   Effective Radius Method.

.. py:currentmodule:: RefractionModelEffectiveRadiusMethod

Overview
--------

.. tab-set::

    .. tab-item:: Properties

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.RefractionModelEffectiveRadiusMethod.ceiling`
              - Do not use this property, as it is deprecated. Refraction will be ignored if object altitude is higher than the ceiling. Value is in meters.
            * - :py:attr:`~ansys.stk.core.stkobjects.RefractionModelEffectiveRadiusMethod.ceiling2`
              - Refraction will be ignored if object altitude is higher than the ceiling. Uses Distance Dimension.
            * - :py:attr:`~ansys.stk.core.stkobjects.RefractionModelEffectiveRadiusMethod.effective_radius`
              - Effective radius used to compute refracted elevation. Dimensionless.
            * - :py:attr:`~ansys.stk.core.stkobjects.RefractionModelEffectiveRadiusMethod.max_target_altitude2`
              - Maximum altitude of target for which the refraction will be computed unless extrapolation is used. Uses Distance Dimension.
            * - :py:attr:`~ansys.stk.core.stkobjects.RefractionModelEffectiveRadiusMethod.maximum_target_altitude`
              - Do not use this property, as it is deprecated. Maximum altitude of target for which the refraction will be computed unless extrapolation is used. Value is in meters.
            * - :py:attr:`~ansys.stk.core.stkobjects.RefractionModelEffectiveRadiusMethod.use_extrapolation`
              - Flag controls whether extrapolation is used past the maximum target altitude.


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkobjects import RefractionModelEffectiveRadiusMethod


Property detail
---------------

.. py:property:: ceiling
    :canonical: ansys.stk.core.stkobjects.RefractionModelEffectiveRadiusMethod.ceiling
    :type: float

    Do not use this property, as it is deprecated. Refraction will be ignored if object altitude is higher than the ceiling. Value is in meters.

.. py:property:: ceiling2
    :canonical: ansys.stk.core.stkobjects.RefractionModelEffectiveRadiusMethod.ceiling2
    :type: float

    Refraction will be ignored if object altitude is higher than the ceiling. Uses Distance Dimension.

.. py:property:: effective_radius
    :canonical: ansys.stk.core.stkobjects.RefractionModelEffectiveRadiusMethod.effective_radius
    :type: float

    Effective radius used to compute refracted elevation. Dimensionless.

.. py:property:: max_target_altitude2
    :canonical: ansys.stk.core.stkobjects.RefractionModelEffectiveRadiusMethod.max_target_altitude2
    :type: float

    Maximum altitude of target for which the refraction will be computed unless extrapolation is used. Uses Distance Dimension.

.. py:property:: maximum_target_altitude
    :canonical: ansys.stk.core.stkobjects.RefractionModelEffectiveRadiusMethod.maximum_target_altitude
    :type: float

    Do not use this property, as it is deprecated. Maximum altitude of target for which the refraction will be computed unless extrapolation is used. Value is in meters.

.. py:property:: use_extrapolation
    :canonical: ansys.stk.core.stkobjects.RefractionModelEffectiveRadiusMethod.use_extrapolation
    :type: bool

    Flag controls whether extrapolation is used past the maximum target altitude.


