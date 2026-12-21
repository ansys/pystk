IGroundLocation
===============

.. py:class:: ansys.stk.core.stkobjects.IGroundLocation

   Interface containing properties common to ground location objects (i.e. Target, Place, and Facility).

.. py:currentmodule:: IGroundLocation

Overview
--------

.. tab-set::

    .. tab-item:: Methods

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.IGroundLocation.get_az_el_mask`
              - Get the az-el mask. A member of the AzElMaskType enumeration.
            * - :py:attr:`~ansys.stk.core.stkobjects.IGroundLocation.get_az_el_mask_data`
              - Get az-el mask data.
            * - :py:attr:`~ansys.stk.core.stkobjects.IGroundLocation.reset_az_el_mask`
              - Reset the az-el mask.
            * - :py:attr:`~ansys.stk.core.stkobjects.IGroundLocation.set_az_el_mask`
              - Set an az-el mask. A member of the AzElMaskType enumeration.

    .. tab-item:: Properties

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.IGroundLocation.access_constraints`
              - Get the constraints imposed on the ground location.
            * - :py:attr:`~ansys.stk.core.stkobjects.IGroundLocation.altitude_reference`
              - Get or set the altitude reference of the object.
            * - :py:attr:`~ansys.stk.core.stkobjects.IGroundLocation.chain_analysis_options`
              - Get the ground location's chain analysis options.
            * - :py:attr:`~ansys.stk.core.stkobjects.IGroundLocation.ground_location_graphics`
              - Get the 2D Graphics properties of the ground location.
            * - :py:attr:`~ansys.stk.core.stkobjects.IGroundLocation.ground_location_graphics_3d`
              - Get the 3D Graphics properties of the ground location.
            * - :py:attr:`~ansys.stk.core.stkobjects.IGroundLocation.height_above_ground`
              - Height of ground location above its model of the ground. Height is measured along the normal to surface defined by reference ellipsoid of the central body. Models the ground as an ellipsoid passing through the ground position. Uses Distance Dimension.
            * - :py:attr:`~ansys.stk.core.stkobjects.IGroundLocation.laser_environment`
              - Get the laser environment.
            * - :py:attr:`~ansys.stk.core.stkobjects.IGroundLocation.lighting_maximum_step`
              - Get or set the maximum step size to use when computing lighting. Only applies (and only can be set) when LightingObstructionModel is eLightingObstructionAzElMask or eLightingObstructionTerrain. Uses Time Dimension.
            * - :py:attr:`~ansys.stk.core.stkobjects.IGroundLocation.lighting_obstruction_model`
              - Get or set the obstruction model used in lighting computations.
            * - :py:attr:`~ansys.stk.core.stkobjects.IGroundLocation.local_time_offset`
              - The amount of the time offset from GMT, if this option is used. Uses Time Dimension.
            * - :py:attr:`~ansys.stk.core.stkobjects.IGroundLocation.max_range_when_computing_az_el_mask`
              - Get or set the maximum range to use when computing the az el mask using terrain data. Zero indicates to use algorithm default. Only applies when GetAzElMask returns eTerrainData (cannot be set if eMaskFile). Uses Distance Dimension.
            * - :py:attr:`~ansys.stk.core.stkobjects.IGroundLocation.position`
              - Get the position of the ground location.
            * - :py:attr:`~ansys.stk.core.stkobjects.IGroundLocation.radar_cross_section`
              - Return the radar cross section.
            * - :py:attr:`~ansys.stk.core.stkobjects.IGroundLocation.rf_environment`
              - Get the RF environment.
            * - :py:attr:`~ansys.stk.core.stkobjects.IGroundLocation.save_terrain_mask_data_in_binary`
              - Save terrain az-el mask data in binary.
            * - :py:attr:`~ansys.stk.core.stkobjects.IGroundLocation.terrain_norm`
              - Get or set the normal to the local terrain.
            * - :py:attr:`~ansys.stk.core.stkobjects.IGroundLocation.terrain_norm_data`
              - Data used in specifying terrain slope.
            * - :py:attr:`~ansys.stk.core.stkobjects.IGroundLocation.use_local_time_offset`
              - Opt whether to use a local time offset from GMT.
            * - :py:attr:`~ansys.stk.core.stkobjects.IGroundLocation.use_terrain`
              - Opt whether to set altitude automatically by using terrain data.


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkobjects import IGroundLocation


Property detail
---------------

.. py:property:: access_constraints
    :canonical: ansys.stk.core.stkobjects.IGroundLocation.access_constraints
    :type: AccessConstraintCollection

    Get the constraints imposed on the ground location.

.. py:property:: altitude_reference
    :canonical: ansys.stk.core.stkobjects.IGroundLocation.altitude_reference
    :type: AltitudeReferenceType

    Get or set the altitude reference of the object.

.. py:property:: chain_analysis_options
    :canonical: ansys.stk.core.stkobjects.IGroundLocation.chain_analysis_options
    :type: ChainAnalysisOptions

    Get the ground location's chain analysis options.

.. py:property:: ground_location_graphics
    :canonical: ansys.stk.core.stkobjects.IGroundLocation.ground_location_graphics
    :type: IGroundLocationGraphics

    Get the 2D Graphics properties of the ground location.

.. py:property:: ground_location_graphics_3d
    :canonical: ansys.stk.core.stkobjects.IGroundLocation.ground_location_graphics_3d
    :type: IGroundLocationGraphics3D

    Get the 3D Graphics properties of the ground location.

.. py:property:: height_above_ground
    :canonical: ansys.stk.core.stkobjects.IGroundLocation.height_above_ground
    :type: float

    Height of ground location above its model of the ground. Height is measured along the normal to surface defined by reference ellipsoid of the central body. Models the ground as an ellipsoid passing through the ground position. Uses Distance Dimension.

.. py:property:: laser_environment
    :canonical: ansys.stk.core.stkobjects.IGroundLocation.laser_environment
    :type: PlatformLaserEnvironment

    Get the laser environment.

.. py:property:: lighting_maximum_step
    :canonical: ansys.stk.core.stkobjects.IGroundLocation.lighting_maximum_step
    :type: float

    Get or set the maximum step size to use when computing lighting. Only applies (and only can be set) when LightingObstructionModel is eLightingObstructionAzElMask or eLightingObstructionTerrain. Uses Time Dimension.

.. py:property:: lighting_obstruction_model
    :canonical: ansys.stk.core.stkobjects.IGroundLocation.lighting_obstruction_model
    :type: LightingObstructionModelType

    Get or set the obstruction model used in lighting computations.

.. py:property:: local_time_offset
    :canonical: ansys.stk.core.stkobjects.IGroundLocation.local_time_offset
    :type: float

    The amount of the time offset from GMT, if this option is used. Uses Time Dimension.

.. py:property:: max_range_when_computing_az_el_mask
    :canonical: ansys.stk.core.stkobjects.IGroundLocation.max_range_when_computing_az_el_mask
    :type: float

    Get or set the maximum range to use when computing the az el mask using terrain data. Zero indicates to use algorithm default. Only applies when GetAzElMask returns eTerrainData (cannot be set if eMaskFile). Uses Distance Dimension.

.. py:property:: position
    :canonical: ansys.stk.core.stkobjects.IGroundLocation.position
    :type: IPosition

    Get the position of the ground location.

.. py:property:: radar_cross_section
    :canonical: ansys.stk.core.stkobjects.IGroundLocation.radar_cross_section
    :type: RadarCrossSectionInheritable

    Return the radar cross section.

.. py:property:: rf_environment
    :canonical: ansys.stk.core.stkobjects.IGroundLocation.rf_environment
    :type: PlatformRFEnvironment

    Get the RF environment.

.. py:property:: save_terrain_mask_data_in_binary
    :canonical: ansys.stk.core.stkobjects.IGroundLocation.save_terrain_mask_data_in_binary
    :type: bool

    Save terrain az-el mask data in binary.

.. py:property:: terrain_norm
    :canonical: ansys.stk.core.stkobjects.IGroundLocation.terrain_norm
    :type: TerrainNormalType

    Get or set the normal to the local terrain.

.. py:property:: terrain_norm_data
    :canonical: ansys.stk.core.stkobjects.IGroundLocation.terrain_norm_data
    :type: ITerrainNormData

    Data used in specifying terrain slope.

.. py:property:: use_local_time_offset
    :canonical: ansys.stk.core.stkobjects.IGroundLocation.use_local_time_offset
    :type: bool

    Opt whether to use a local time offset from GMT.

.. py:property:: use_terrain
    :canonical: ansys.stk.core.stkobjects.IGroundLocation.use_terrain
    :type: bool

    Opt whether to set altitude automatically by using terrain data.

Method detail
-------------

.. py:method:: get_az_el_mask(self) -> AzElMaskType
    :canonical: ansys.stk.core.stkobjects.IGroundLocation.get_az_el_mask

    Get the az-el mask. A member of the AzElMaskType enumeration.

    :Returns:

        :obj:`~AzElMaskType`

.. py:method:: get_az_el_mask_data(self) -> typing.Any
    :canonical: ansys.stk.core.stkobjects.IGroundLocation.get_az_el_mask_data

    Get az-el mask data.

    :Returns:

        :obj:`~typing.Any`

.. py:method:: reset_az_el_mask(self) -> None
    :canonical: ansys.stk.core.stkobjects.IGroundLocation.reset_az_el_mask

    Reset the az-el mask.

    :Returns:

        :obj:`~None`

.. py:method:: set_az_el_mask(self, type: AzElMaskType, data: typing.Any) -> None
    :canonical: ansys.stk.core.stkobjects.IGroundLocation.set_az_el_mask

    Set an az-el mask. A member of the AzElMaskType enumeration.

    :Parameters:

        **type** : :obj:`~AzElMaskType`

        **data** : :obj:`~typing.Any`


    :Returns:

        :obj:`~None`


