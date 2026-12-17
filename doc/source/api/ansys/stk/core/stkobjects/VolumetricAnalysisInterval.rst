VolumetricAnalysisInterval
==========================

.. py:class:: ansys.stk.core.stkobjects.VolumetricAnalysisInterval

   Class defining the volumetric analysis interval.

.. py:currentmodule:: VolumetricAnalysisInterval

Overview
--------

.. tab-set::

    .. tab-item:: Methods

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.VolumetricAnalysisInterval.set_spatial_calcuation_evaluation_type`
              - Evaluate spatial calculation type, using the VolumetricSpatialCalculationEvaluationType enumeration.

    .. tab-item:: Properties

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.VolumetricAnalysisInterval.analysis_interval`
              - The volume analysis interval or interval list.
            * - :py:attr:`~ansys.stk.core.stkobjects.VolumetricAnalysisInterval.available_analysis_intervals`
              - Get the available analysis intervals.
            * - :py:attr:`~ansys.stk.core.stkobjects.VolumetricAnalysisInterval.available_times_from_time_array`
              - Get the available times from time array.
            * - :py:attr:`~ansys.stk.core.stkobjects.VolumetricAnalysisInterval.evaluation_of_spatial_calculation_type`
              - Get evaluation of spatial calculation type. A member of the VolumetricSpatialCalculationEvaluationType enumeration.
            * - :py:attr:`~ansys.stk.core.stkobjects.VolumetricAnalysisInterval.step_size`
              - Do not use this property, as it is deprecated. Gets or sets the step size. Value is in seconds.
            * - :py:attr:`~ansys.stk.core.stkobjects.VolumetricAnalysisInterval.step_size2`
              - Get or set the step size. Uses Time Dimension.
            * - :py:attr:`~ansys.stk.core.stkobjects.VolumetricAnalysisInterval.time_array`
              - The time array when Evaluation of spatial calculation at times from time array is used.


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkobjects import VolumetricAnalysisInterval


Property detail
---------------

.. py:property:: analysis_interval
    :canonical: ansys.stk.core.stkobjects.VolumetricAnalysisInterval.analysis_interval
    :type: str

    The volume analysis interval or interval list.

.. py:property:: available_analysis_intervals
    :canonical: ansys.stk.core.stkobjects.VolumetricAnalysisInterval.available_analysis_intervals
    :type: list

    Get the available analysis intervals.

.. py:property:: available_times_from_time_array
    :canonical: ansys.stk.core.stkobjects.VolumetricAnalysisInterval.available_times_from_time_array
    :type: list

    Get the available times from time array.

.. py:property:: evaluation_of_spatial_calculation_type
    :canonical: ansys.stk.core.stkobjects.VolumetricAnalysisInterval.evaluation_of_spatial_calculation_type
    :type: VolumetricSpatialCalculationEvaluationType

    Get evaluation of spatial calculation type. A member of the VolumetricSpatialCalculationEvaluationType enumeration.

.. py:property:: step_size
    :canonical: ansys.stk.core.stkobjects.VolumetricAnalysisInterval.step_size
    :type: float

    Do not use this property, as it is deprecated. Gets or sets the step size. Value is in seconds.

.. py:property:: step_size2
    :canonical: ansys.stk.core.stkobjects.VolumetricAnalysisInterval.step_size2
    :type: float

    Get or set the step size. Uses Time Dimension.

.. py:property:: time_array
    :canonical: ansys.stk.core.stkobjects.VolumetricAnalysisInterval.time_array
    :type: str

    The time array when Evaluation of spatial calculation at times from time array is used.

Method detail
-------------

.. py:method:: set_spatial_calcuation_evaluation_type(self, spatial_calc_eval_type: VolumetricSpatialCalculationEvaluationType) -> None
    :canonical: ansys.stk.core.stkobjects.VolumetricAnalysisInterval.set_spatial_calcuation_evaluation_type

    Evaluate spatial calculation type, using the VolumetricSpatialCalculationEvaluationType enumeration.

    :Parameters:

        **spatial_calc_eval_type** : :obj:`~VolumetricSpatialCalculationEvaluationType`


    :Returns:

        :obj:`~None`


