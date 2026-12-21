IAntennaVolumeGeneratorFactory
==============================

.. py:class:: ansys.stk.core.stkobjects.IAntennaVolumeGeneratorFactory

   Provide an interface for constructing antenna volume generators.

.. py:currentmodule:: IAntennaVolumeGeneratorFactory

Overview
--------

.. tab-set::

    .. tab-item:: Methods

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.IAntennaVolumeGeneratorFactory.construct_generator`
              - Construct a new antenna volume generator instance.


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkobjects import IAntennaVolumeGeneratorFactory

Method detail
-------------

.. py:method:: construct_generator(self) -> AntennaVolumeGenerator
    :canonical: ansys.stk.core.stkobjects.IAntennaVolumeGeneratorFactory.construct_generator

    Construct a new antenna volume generator instance.

    :Returns:

        :obj:`~AntennaVolumeGenerator`


