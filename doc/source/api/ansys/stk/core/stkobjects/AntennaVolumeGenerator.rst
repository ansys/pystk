AntennaVolumeGenerator
======================

.. py:class:: ansys.stk.core.stkobjects.AntennaVolumeGenerator

   Class defining the antenna object.

.. py:currentmodule:: AntennaVolumeGenerator

Overview
--------

.. tab-set::

    .. tab-item:: Methods

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaVolumeGenerator.generate_gltf`
              - Generate the glTF antenna volume mesh in the default body coordinate system.
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaVolumeGenerator.generate_gltf_in_system`
              - Generate the glTF antenna volume mesh in the supplied coordinate system.
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaVolumeGenerator.generate_gltf_in_system_to_file`
              - Generate the glTF antenna volume mesh in the supplied coordinate system and write to file.
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaVolumeGenerator.generate_gltf_to_file`
              - Generate the glTF antenna volume mesh in the default body coordinate system and write to file.

    .. tab-item:: Properties

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaVolumeGenerator.coloring_method`
              - Get the volume coloring method properties
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaVolumeGenerator.grid_definition`
              - Get the volume grid definition method properties
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaVolumeGenerator.minimum_displayed_gain`
              - Get or set the minimum displayed gain value. Values of the gain volume less than this value will not appear in the resulting volume.
            * - :py:attr:`~ansys.stk.core.stkobjects.AntennaVolumeGenerator.size_scale_factor`
              - Get or set the scale factor for sizing the volume in km/dB.


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkobjects import AntennaVolumeGenerator


Property detail
---------------

.. py:property:: coloring_method
    :canonical: ansys.stk.core.stkobjects.AntennaVolumeGenerator.coloring_method
    :type: IAntennaVolumeColoringMethod

    Get the volume coloring method properties

.. py:property:: grid_definition
    :canonical: ansys.stk.core.stkobjects.AntennaVolumeGenerator.grid_definition
    :type: IAntennaVolumeGridDefinitionMethod

    Get the volume grid definition method properties

.. py:property:: minimum_displayed_gain
    :canonical: ansys.stk.core.stkobjects.AntennaVolumeGenerator.minimum_displayed_gain
    :type: float

    Get or set the minimum displayed gain value. Values of the gain volume less than this value will not appear in the resulting volume.

.. py:property:: size_scale_factor
    :canonical: ansys.stk.core.stkobjects.AntennaVolumeGenerator.size_scale_factor
    :type: float

    Get or set the scale factor for sizing the volume in km/dB.

Method detail
-------------

.. py:method:: generate_gltf(self, time: float) -> list
    :canonical: ansys.stk.core.stkobjects.AntennaVolumeGenerator.generate_gltf

    Generate the glTF antenna volume mesh in the default body coordinate system.

    :Parameters:

        **time** : :obj:`~float`


    :Returns:

        :obj:`~list`

.. py:method:: generate_gltf_in_system(self, time: float, desired_system: IVectorGeometryToolSystem) -> list
    :canonical: ansys.stk.core.stkobjects.AntennaVolumeGenerator.generate_gltf_in_system

    Generate the glTF antenna volume mesh in the supplied coordinate system.

    :Parameters:

        **time** : :obj:`~float`

        **desired_system** : :obj:`~IVectorGeometryToolSystem`


    :Returns:

        :obj:`~list`

.. py:method:: generate_gltf_in_system_to_file(self, time: float, desired_system: IVectorGeometryToolSystem, gltf_file_path: str) -> None
    :canonical: ansys.stk.core.stkobjects.AntennaVolumeGenerator.generate_gltf_in_system_to_file

    Generate the glTF antenna volume mesh in the supplied coordinate system and write to file.

    :Parameters:

        **time** : :obj:`~float`

        **desired_system** : :obj:`~IVectorGeometryToolSystem`

        **gltf_file_path** : :obj:`~str`


    :Returns:

        :obj:`~None`

.. py:method:: generate_gltf_to_file(self, time: float, gltf_file_path: str) -> None
    :canonical: ansys.stk.core.stkobjects.AntennaVolumeGenerator.generate_gltf_to_file

    Generate the glTF antenna volume mesh in the default body coordinate system and write to file.

    :Parameters:

        **time** : :obj:`~float`

        **gltf_file_path** : :obj:`~str`


    :Returns:

        :obj:`~None`


