AntennaModelParabolic
=====================

.. py:class:: ansys.stk.core.stkobjects.AntennaModelParabolic

   Bases: :py:class:`~ansys.stk.core.stkobjects.IAntennaModel`, :py:class:`~ansys.stk.core.stkobjects.IAntennaFarFieldDataPatternSource`, :py:class:`~ansys.stk.core.stkobjects.IComponentInfo`, :py:class:`~ansys.stk.core.stkobjects.ICloneable`

   Class defining a parabolic antenna model.

.. py:currentmodule:: AntennaModelParabolic

Overview
--------

.. tab-set::

    .. tab-item:: Properties

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaModelParabolic.backlobe_gain`
              - Get or set the back-lobe gain.
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaModelParabolic.beamwidth`
              - Get or set the beamwidth.
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaModelParabolic.diameter`
              - Get or set the diameter.
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaModelParabolic.efficiency`
              - Get or set the efficiency.
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaModelParabolic.input_type`
              - Get or set the input type.
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaModelParabolic.mainlobe_gain`
              - Get or set the main-lobe gain.
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaModelParabolic.use_backlobe_as_mainlobe_attenuation`
              - Get or set the use back-lobe gain as main-lobe attenuation flag.


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkobjects import AntennaModelParabolic


Property detail
---------------

.. py:property:: backlobe_gain
    :canonical: ansys.stk.core.stkobjects.AntennaModelParabolic.backlobe_gain
    :type: float

    Get or set the back-lobe gain.

.. py:property:: beamwidth
    :canonical: ansys.stk.core.stkobjects.AntennaModelParabolic.beamwidth
    :type: typing.Any

    Get or set the beamwidth.

.. py:property:: diameter
    :canonical: ansys.stk.core.stkobjects.AntennaModelParabolic.diameter
    :type: float

    Get or set the diameter.

.. py:property:: efficiency
    :canonical: ansys.stk.core.stkobjects.AntennaModelParabolic.efficiency
    :type: float

    Get or set the efficiency.

.. py:property:: input_type
    :canonical: ansys.stk.core.stkobjects.AntennaModelParabolic.input_type
    :type: AntennaModelInputType

    Get or set the input type.

.. py:property:: mainlobe_gain
    :canonical: ansys.stk.core.stkobjects.AntennaModelParabolic.mainlobe_gain
    :type: float

    Get or set the main-lobe gain.

.. py:property:: use_backlobe_as_mainlobe_attenuation
    :canonical: ansys.stk.core.stkobjects.AntennaModelParabolic.use_backlobe_as_mainlobe_attenuation
    :type: bool

    Get or set the use back-lobe gain as main-lobe attenuation flag.


