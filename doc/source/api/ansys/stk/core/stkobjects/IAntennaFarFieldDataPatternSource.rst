IAntennaFarFieldDataPatternSource
=================================

.. py:class:: ansys.stk.core.stkobjects.IAntennaFarFieldDataPatternSource

   Provide access to the properties for exporting antenna far field pattern data to an Ansys FFD formatted text file.

.. py:currentmodule:: IAntennaFarFieldDataPatternSource

Overview
--------

.. tab-set::

    .. tab-item:: Methods

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.IAntennaFarFieldDataPatternSource.export_far_field_data_to_file`
              - Write the antenna far field pattern data to a file.


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkobjects import IAntennaFarFieldDataPatternSource

Method detail
-------------

.. py:method:: export_far_field_data_to_file(self, time: float, frequency: float, polarization_tilt_angle: float, polarization_axial_ratio: float, clock_angle_count: int, cone_angle_count: int, file_path: str) -> None
    :canonical: ansys.stk.core.stkobjects.IAntennaFarFieldDataPatternSource.export_far_field_data_to_file

    Write the antenna far field pattern data to a file.

    :Parameters:

        **time** : :obj:`~float`

        **frequency** : :obj:`~float`

        **polarization_tilt_angle** : :obj:`~float`

        **polarization_axial_ratio** : :obj:`~float`

        **clock_angle_count** : :obj:`~int`

        **cone_angle_count** : :obj:`~int`

        **file_path** : :obj:`~str`


    :Returns:

        :obj:`~None`


