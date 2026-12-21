STKPreferencesCesiumIonConfigurationsCollection
===============================================

.. py:class:: ansys.stk.core.stkobjects.STKPreferencesCesiumIonConfigurationsCollection

   Class defining the cesium ion config collection.

.. py:currentmodule:: STKPreferencesCesiumIonConfigurationsCollection

Overview
--------

.. tab-set::

    .. tab-item:: Methods

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesCesiumIonConfigurationsCollection.add`
              - Add a cesium ion config item.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesCesiumIonConfigurationsCollection.item`
              - Given an index, returns an STKPreferencesCesiumIonConfiguration interface.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesCesiumIonConfigurationsCollection.remove_at`
              - Remove a cesium ion config at given index.

    .. tab-item:: Properties

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesCesiumIonConfigurationsCollection._new_enum`
              - Enumerates through the collection.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesCesiumIonConfigurationsCollection.count`
              - The number of items in the collection.


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkobjects import STKPreferencesCesiumIonConfigurationsCollection


Property detail
---------------

.. py:property:: _new_enum
    :canonical: ansys.stk.core.stkobjects.STKPreferencesCesiumIonConfigurationsCollection._new_enum
    :type: EnumeratorProxy

    Enumerates through the collection.

.. py:property:: count
    :canonical: ansys.stk.core.stkobjects.STKPreferencesCesiumIonConfigurationsCollection.count
    :type: int

    The number of items in the collection.

Method detail
-------------

.. py:method:: add(self, server_name: str, end_point_url: str, access_tokens: list) -> STKPreferencesCesiumIonConfiguration
    :canonical: ansys.stk.core.stkobjects.STKPreferencesCesiumIonConfigurationsCollection.add

    Add a cesium ion config item.

    :Parameters:

        **server_name** : :obj:`~str`

        **end_point_url** : :obj:`~str`

        **access_tokens** : :obj:`~list`


    :Returns:

        :obj:`~STKPreferencesCesiumIonConfiguration`

.. py:method:: item(self, index: int) -> STKPreferencesCesiumIonConfiguration
    :canonical: ansys.stk.core.stkobjects.STKPreferencesCesiumIonConfigurationsCollection.item

    Given an index, returns an STKPreferencesCesiumIonConfiguration interface.

    :Parameters:

        **index** : :obj:`~int`


    :Returns:

        :obj:`~STKPreferencesCesiumIonConfiguration`

.. py:method:: remove_at(self, index: int) -> None
    :canonical: ansys.stk.core.stkobjects.STKPreferencesCesiumIonConfigurationsCollection.remove_at

    Remove a cesium ion config at given index.

    :Parameters:

        **index** : :obj:`~int`


    :Returns:

        :obj:`~None`


