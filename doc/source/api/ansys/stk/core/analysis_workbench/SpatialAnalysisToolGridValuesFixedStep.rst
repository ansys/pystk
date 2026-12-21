SpatialAnalysisToolGridValuesFixedStep
======================================

.. py:class:: ansys.stk.core.analysis_workbench.SpatialAnalysisToolGridValuesFixedStep

   Bases: :py:class:`~ansys.stk.core.analysis_workbench.ISpatialAnalysisToolGridValuesMethod`

   Fixed step grid values.

.. py:currentmodule:: SpatialAnalysisToolGridValuesFixedStep

Overview
--------

.. tab-set::

    .. tab-item:: Properties

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.analysis_workbench.SpatialAnalysisToolGridValuesFixedStep.include_minimum_maximum`
              - Flag indicating whether to include minimum and maximum coordinate values in the defined set of values.
            * - :py:attr:`~ansys.stk.core.analysis_workbench.SpatialAnalysisToolGridValuesFixedStep.max_ex`
              - Maximum coordinate value.
            * - :py:attr:`~ansys.stk.core.analysis_workbench.SpatialAnalysisToolGridValuesFixedStep.maximum`
              - Do not use this property, as it is deprecated. Use MaxEx instead.
            * - :py:attr:`~ansys.stk.core.analysis_workbench.SpatialAnalysisToolGridValuesFixedStep.min_ex`
              - Minimum coordinate value.
            * - :py:attr:`~ansys.stk.core.analysis_workbench.SpatialAnalysisToolGridValuesFixedStep.minimum`
              - Do not use this property, as it is deprecated. Use MinEx instead.
            * - :py:attr:`~ansys.stk.core.analysis_workbench.SpatialAnalysisToolGridValuesFixedStep.reference_value`
              - Do not use this property, as it is deprecated. Use ReferenceValueEx instead.
            * - :py:attr:`~ansys.stk.core.analysis_workbench.SpatialAnalysisToolGridValuesFixedStep.reference_value_ex`
              - Reference coordinate value from which steps are taken.
            * - :py:attr:`~ansys.stk.core.analysis_workbench.SpatialAnalysisToolGridValuesFixedStep.step`
              - Do not use this property, as it is deprecated. Use StepEx instead.
            * - :py:attr:`~ansys.stk.core.analysis_workbench.SpatialAnalysisToolGridValuesFixedStep.step_ex`
              - Step between subsequent coordinate values.


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.analysis_workbench import SpatialAnalysisToolGridValuesFixedStep


Property detail
---------------

.. py:property:: include_minimum_maximum
    :canonical: ansys.stk.core.analysis_workbench.SpatialAnalysisToolGridValuesFixedStep.include_minimum_maximum
    :type: bool

    Flag indicating whether to include minimum and maximum coordinate values in the defined set of values.

.. py:property:: max_ex
    :canonical: ansys.stk.core.analysis_workbench.SpatialAnalysisToolGridValuesFixedStep.max_ex
    :type: Quantity

    Maximum coordinate value.

.. py:property:: maximum
    :canonical: ansys.stk.core.analysis_workbench.SpatialAnalysisToolGridValuesFixedStep.maximum
    :type: float

    Do not use this property, as it is deprecated. Use MaxEx instead.

.. py:property:: min_ex
    :canonical: ansys.stk.core.analysis_workbench.SpatialAnalysisToolGridValuesFixedStep.min_ex
    :type: Quantity

    Minimum coordinate value.

.. py:property:: minimum
    :canonical: ansys.stk.core.analysis_workbench.SpatialAnalysisToolGridValuesFixedStep.minimum
    :type: float

    Do not use this property, as it is deprecated. Use MinEx instead.

.. py:property:: reference_value
    :canonical: ansys.stk.core.analysis_workbench.SpatialAnalysisToolGridValuesFixedStep.reference_value
    :type: float

    Do not use this property, as it is deprecated. Use ReferenceValueEx instead.

.. py:property:: reference_value_ex
    :canonical: ansys.stk.core.analysis_workbench.SpatialAnalysisToolGridValuesFixedStep.reference_value_ex
    :type: Quantity

    Reference coordinate value from which steps are taken.

.. py:property:: step
    :canonical: ansys.stk.core.analysis_workbench.SpatialAnalysisToolGridValuesFixedStep.step
    :type: float

    Do not use this property, as it is deprecated. Use StepEx instead.

.. py:property:: step_ex
    :canonical: ansys.stk.core.analysis_workbench.SpatialAnalysisToolGridValuesFixedStep.step_ex
    :type: Quantity

    Step between subsequent coordinate values.


