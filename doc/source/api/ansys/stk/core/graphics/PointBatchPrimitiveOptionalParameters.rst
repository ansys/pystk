PointBatchPrimitiveOptionalParameters
=====================================

.. py:class:: ansys.stk.core.graphics.PointBatchPrimitiveOptionalParameters

   Optional per-point parameters for point batch primitive that overrides the point batch primitive's global parameters...

.. py:currentmodule:: PointBatchPrimitiveOptionalParameters

Overview
--------

.. tab-set::

    .. tab-item:: Methods

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.graphics.PointBatchPrimitiveOptionalParameters.set_colors`
              - Define a collection of colors, one for each point in the point batch.
            * - :py:attr:`~ansys.stk.core.graphics.PointBatchPrimitiveOptionalParameters.set_min_max_view_distances`
              - Define a collection of min/max view distances, one for each point in the point batch. Individual points will be displayed if the camera is within the min/max distance for the point.
            * - :py:attr:`~ansys.stk.core.graphics.PointBatchPrimitiveOptionalParameters.set_outline_colors`
              - Define a collection of colors, one for each point in the point batch.
            * - :py:attr:`~ansys.stk.core.graphics.PointBatchPrimitiveOptionalParameters.set_outline_thickness`
              - Define a collection of outline thickness values, one for each point in the point batch.
            * - :py:attr:`~ansys.stk.core.graphics.PointBatchPrimitiveOptionalParameters.set_pixel_sizes`
              - Define a collection of pixel sizes, one for each point in the point batch.


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.graphics import PointBatchPrimitiveOptionalParameters

Method detail
-------------

.. py:method:: set_colors(self, colors: list) -> None
    :canonical: ansys.stk.core.graphics.PointBatchPrimitiveOptionalParameters.set_colors

    Define a collection of colors, one for each point in the point batch.

    :Parameters:

        **colors** : :obj:`~list`


    :Returns:

        :obj:`~None`

.. py:method:: set_min_max_view_distances(self, min_max_distances: list) -> None
    :canonical: ansys.stk.core.graphics.PointBatchPrimitiveOptionalParameters.set_min_max_view_distances

    Define a collection of min/max view distances, one for each point in the point batch. Individual points will be displayed if the camera is within the min/max distance for the point.

    :Parameters:

        **min_max_distances** : :obj:`~list`


    :Returns:

        :obj:`~None`

.. py:method:: set_outline_colors(self, colors: list) -> None
    :canonical: ansys.stk.core.graphics.PointBatchPrimitiveOptionalParameters.set_outline_colors

    Define a collection of colors, one for each point in the point batch.

    :Parameters:

        **colors** : :obj:`~list`


    :Returns:

        :obj:`~None`

.. py:method:: set_outline_thickness(self, outline_thicknesses: list) -> None
    :canonical: ansys.stk.core.graphics.PointBatchPrimitiveOptionalParameters.set_outline_thickness

    Define a collection of outline thickness values, one for each point in the point batch.

    :Parameters:

        **outline_thicknesses** : :obj:`~list`


    :Returns:

        :obj:`~None`

.. py:method:: set_pixel_sizes(self, pixel_sizes: list) -> None
    :canonical: ansys.stk.core.graphics.PointBatchPrimitiveOptionalParameters.set_pixel_sizes

    Define a collection of pixel sizes, one for each point in the point batch.

    :Parameters:

        **pixel_sizes** : :obj:`~list`


    :Returns:

        :obj:`~None`


