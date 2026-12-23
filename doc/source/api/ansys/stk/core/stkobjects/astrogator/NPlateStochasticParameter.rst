NPlateStochasticParameter
=========================

.. py:class:: ansys.stk.core.stkobjects.astrogator.NPlateStochasticParameter

   NPlate Stochastic Parameter definition.

.. py:currentmodule:: NPlateStochasticParameter

Overview
--------

.. tab-set::

    .. tab-item:: Properties

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.astrogator.NPlateStochasticParameter.estimate_parameter`
              - True if estimating this parameter.
            * - :py:attr:`~ansys.stk.core.stkobjects.astrogator.NPlateStochasticParameter.half_life`
              - Do not use this property, as it is deprecated. Half-life of the parameter. Value is in seconds.
            * - :py:attr:`~ansys.stk.core.stkobjects.astrogator.NPlateStochasticParameter.half_life2`
              - Half-life of the parameter. Uses Time Dimension.
            * - :py:attr:`~ansys.stk.core.stkobjects.astrogator.NPlateStochasticParameter.long_term_sigma`
              - Long term Sigma value for the parameter.
            * - :py:attr:`~ansys.stk.core.stkobjects.astrogator.NPlateStochasticParameter.name`
              - NPlate Stochastic Parameter name.
            * - :py:attr:`~ansys.stk.core.stkobjects.astrogator.NPlateStochasticParameter.nominal_value`
              - Nominal Value for this N-Plate group.
            * - :py:attr:`~ansys.stk.core.stkobjects.astrogator.NPlateStochasticParameter.sigma`
              - Sigma value for the parameter.


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkobjects.astrogator import NPlateStochasticParameter


Property detail
---------------

.. py:property:: estimate_parameter
    :canonical: ansys.stk.core.stkobjects.astrogator.NPlateStochasticParameter.estimate_parameter
    :type: bool

    True if estimating this parameter.

.. py:property:: half_life
    :canonical: ansys.stk.core.stkobjects.astrogator.NPlateStochasticParameter.half_life
    :type: float

    Do not use this property, as it is deprecated. Half-life of the parameter. Value is in seconds.

.. py:property:: half_life2
    :canonical: ansys.stk.core.stkobjects.astrogator.NPlateStochasticParameter.half_life2
    :type: float

    Half-life of the parameter. Uses Time Dimension.

.. py:property:: long_term_sigma
    :canonical: ansys.stk.core.stkobjects.astrogator.NPlateStochasticParameter.long_term_sigma
    :type: float

    Long term Sigma value for the parameter.

.. py:property:: name
    :canonical: ansys.stk.core.stkobjects.astrogator.NPlateStochasticParameter.name
    :type: str

    NPlate Stochastic Parameter name.

.. py:property:: nominal_value
    :canonical: ansys.stk.core.stkobjects.astrogator.NPlateStochasticParameter.nominal_value
    :type: float

    Nominal Value for this N-Plate group.

.. py:property:: sigma
    :canonical: ansys.stk.core.stkobjects.astrogator.NPlateStochasticParameter.sigma
    :type: float

    Sigma value for the parameter.


