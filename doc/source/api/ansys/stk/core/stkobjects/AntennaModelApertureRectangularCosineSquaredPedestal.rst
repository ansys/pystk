AntennaModelApertureRectangularCosineSquaredPedestal
====================================================

.. py:class:: ansys.stk.core.stkobjects.AntennaModelApertureRectangularCosineSquaredPedestal

   Bases: :py:class:`~ansys.stk.core.stkobjects.IAntennaModel`, :py:class:`~ansys.stk.core.stkobjects.IAntennaFarFieldDataPatternSource`, :py:class:`~ansys.stk.core.stkobjects.IComponentInfo`, :py:class:`~ansys.stk.core.stkobjects.ICloneable`

   Class defining a rectangular cosine squared pedestal aperture antenna model.

.. py:currentmodule:: AntennaModelApertureRectangularCosineSquaredPedestal

Overview
--------

.. tab-set::

    .. tab-item:: Properties

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaModelApertureRectangularCosineSquaredPedestal.backlobe_gain`
              - Get or set the backlobe gain.
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaModelApertureRectangularCosineSquaredPedestal.compute_mainlobe_gain`
              - Get or set the option for computing the mainlobe gain.
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaModelApertureRectangularCosineSquaredPedestal.efficiency`
              - Get or set the efficiency.
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaModelApertureRectangularCosineSquaredPedestal.input_type`
              - Get or set the input type.
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaModelApertureRectangularCosineSquaredPedestal.mainlobe_gain`
              - Get or set the mainlobe gain.
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaModelApertureRectangularCosineSquaredPedestal.pedestal_level`
              - Get or set the pedestal level.
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaModelApertureRectangularCosineSquaredPedestal.use_backlobe_as_mainlobe_attenuation`
              - Get or set the option for using the back lobe gain as a main lobe gain attenuation.
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaModelApertureRectangularCosineSquaredPedestal.x_beamwidth`
              - Get or set the x beamwidth.
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaModelApertureRectangularCosineSquaredPedestal.x_dimension`
              - Get or set the x dimension.
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaModelApertureRectangularCosineSquaredPedestal.y_beamwidth`
              - Get or set the y beamwidth.
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaModelApertureRectangularCosineSquaredPedestal.y_dimension`
              - Get or set the y dimension.


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkobjects import AntennaModelApertureRectangularCosineSquaredPedestal


Property detail
---------------

.. py:property:: backlobe_gain
    :canonical: ansys.stk.core.stkobjects.AntennaModelApertureRectangularCosineSquaredPedestal.backlobe_gain
    :type: float

    Get or set the backlobe gain.

.. py:property:: compute_mainlobe_gain
    :canonical: ansys.stk.core.stkobjects.AntennaModelApertureRectangularCosineSquaredPedestal.compute_mainlobe_gain
    :type: bool

    Get or set the option for computing the mainlobe gain.

.. py:property:: efficiency
    :canonical: ansys.stk.core.stkobjects.AntennaModelApertureRectangularCosineSquaredPedestal.efficiency
    :type: float

    Get or set the efficiency.

.. py:property:: input_type
    :canonical: ansys.stk.core.stkobjects.AntennaModelApertureRectangularCosineSquaredPedestal.input_type
    :type: RectangularApertureInputType

    Get or set the input type.

.. py:property:: mainlobe_gain
    :canonical: ansys.stk.core.stkobjects.AntennaModelApertureRectangularCosineSquaredPedestal.mainlobe_gain
    :type: float

    Get or set the mainlobe gain.

.. py:property:: pedestal_level
    :canonical: ansys.stk.core.stkobjects.AntennaModelApertureRectangularCosineSquaredPedestal.pedestal_level
    :type: float

    Get or set the pedestal level.

.. py:property:: use_backlobe_as_mainlobe_attenuation
    :canonical: ansys.stk.core.stkobjects.AntennaModelApertureRectangularCosineSquaredPedestal.use_backlobe_as_mainlobe_attenuation
    :type: bool

    Get or set the option for using the back lobe gain as a main lobe gain attenuation.

.. py:property:: x_beamwidth
    :canonical: ansys.stk.core.stkobjects.AntennaModelApertureRectangularCosineSquaredPedestal.x_beamwidth
    :type: typing.Any

    Get or set the x beamwidth.

.. py:property:: x_dimension
    :canonical: ansys.stk.core.stkobjects.AntennaModelApertureRectangularCosineSquaredPedestal.x_dimension
    :type: float

    Get or set the x dimension.

.. py:property:: y_beamwidth
    :canonical: ansys.stk.core.stkobjects.AntennaModelApertureRectangularCosineSquaredPedestal.y_beamwidth
    :type: typing.Any

    Get or set the y beamwidth.

.. py:property:: y_dimension
    :canonical: ansys.stk.core.stkobjects.AntennaModelApertureRectangularCosineSquaredPedestal.y_dimension
    :type: float

    Get or set the y dimension.


