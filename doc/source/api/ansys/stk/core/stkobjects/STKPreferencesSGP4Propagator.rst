STKPreferencesSGP4Propagator
============================

.. py:class:: ansys.stk.core.stkobjects.STKPreferencesSGP4Propagator

   Allow configuring SGP4 propagator defaults preferences.

.. py:currentmodule:: STKPreferencesSGP4Propagator

Overview
--------

.. tab-set::

    .. tab-item:: Properties

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesSGP4Propagator.available_routines`
              - List of available routines.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesSGP4Propagator.retrieve_mode`
              - Retrieve mode.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesSGP4Propagator.routine`
              - Get or set the Routine name of the algorithm computing SGP4.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesSGP4Propagator.source_file`
              - Get or set the filepath to the source file)
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesSGP4Propagator.suppress1_point_interpolation_warning`
              - Suppress any 1Pt interpolation warning messages.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesSGP4Propagator.switch_mode`
              - Switch mode.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesSGP4Propagator.update_mode`
              - Update mode.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesSGP4Propagator.use1_point_interpolation`
              - Use 1Pt interpolation (ie re-compute on demand).
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesSGP4Propagator.use1_point_validation`
              - Validate ephemeris generation when using 1Pt interpolation.


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkobjects import STKPreferencesSGP4Propagator


Property detail
---------------

.. py:property:: available_routines
    :canonical: ansys.stk.core.stkobjects.STKPreferencesSGP4Propagator.available_routines
    :type: list

    List of available routines.

.. py:property:: retrieve_mode
    :canonical: ansys.stk.core.stkobjects.STKPreferencesSGP4Propagator.retrieve_mode
    :type: PropagatorSGP4RetrieveMode

    Retrieve mode.

.. py:property:: routine
    :canonical: ansys.stk.core.stkobjects.STKPreferencesSGP4Propagator.routine
    :type: str

    Get or set the Routine name of the algorithm computing SGP4.

.. py:property:: source_file
    :canonical: ansys.stk.core.stkobjects.STKPreferencesSGP4Propagator.source_file
    :type: str

    Get or set the filepath to the source file)

.. py:property:: suppress1_point_interpolation_warning
    :canonical: ansys.stk.core.stkobjects.STKPreferencesSGP4Propagator.suppress1_point_interpolation_warning
    :type: bool

    Suppress any 1Pt interpolation warning messages.

.. py:property:: switch_mode
    :canonical: ansys.stk.core.stkobjects.STKPreferencesSGP4Propagator.switch_mode
    :type: PropagatorSwitchMode

    Switch mode.

.. py:property:: update_mode
    :canonical: ansys.stk.core.stkobjects.STKPreferencesSGP4Propagator.update_mode
    :type: PropagatorUpdateMode

    Update mode.

.. py:property:: use1_point_interpolation
    :canonical: ansys.stk.core.stkobjects.STKPreferencesSGP4Propagator.use1_point_interpolation
    :type: bool

    Use 1Pt interpolation (ie re-compute on demand).

.. py:property:: use1_point_validation
    :canonical: ansys.stk.core.stkobjects.STKPreferencesSGP4Propagator.use1_point_validation
    :type: bool

    Validate ephemeris generation when using 1Pt interpolation.


