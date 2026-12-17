STKPreferencesStandardObjectDataServicesCollection
==================================================

.. py:class:: ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataServicesCollection

   Class defining the standard object data collection.

.. py:currentmodule:: STKPreferencesStandardObjectDataServicesCollection

Overview
--------

.. tab-set::

    .. tab-item:: Methods

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataServicesCollection.add`
              - Add a standard object data item.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataServicesCollection.item`
              - Given an index, returns an STKPreferencesStandardObjectDataService interface.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataServicesCollection.remove_at`
              - Remove a standard object data item at given index.

    .. tab-item:: Properties

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataServicesCollection._new_enum`
              - Enumerates through the collection.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataServicesCollection.count`
              - The number of items in the collection.


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkobjects import STKPreferencesStandardObjectDataServicesCollection


Property detail
---------------

.. py:property:: _new_enum
    :canonical: ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataServicesCollection._new_enum
    :type: EnumeratorProxy

    Enumerates through the collection.

.. py:property:: count
    :canonical: ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataServicesCollection.count
    :type: int

    The number of items in the collection.

Method detail
-------------

.. py:method:: add(self, name: str, description: str, scheme: str, port: int, host: str, path: str, is_active: bool) -> STKPreferencesStandardObjectDataService
    :canonical: ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataServicesCollection.add

    Add a standard object data item.

    :Parameters:

        **name** : :obj:`~str`

        **description** : :obj:`~str`

        **scheme** : :obj:`~str`

        **port** : :obj:`~int`

        **host** : :obj:`~str`

        **path** : :obj:`~str`

        **is_active** : :obj:`~bool`


    :Returns:

        :obj:`~STKPreferencesStandardObjectDataService`

.. py:method:: item(self, index: int) -> STKPreferencesStandardObjectDataService
    :canonical: ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataServicesCollection.item

    Given an index, returns an STKPreferencesStandardObjectDataService interface.

    :Parameters:

        **index** : :obj:`~int`


    :Returns:

        :obj:`~STKPreferencesStandardObjectDataService`

.. py:method:: remove_at(self, index: int) -> None
    :canonical: ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataServicesCollection.remove_at

    Remove a standard object data item at given index.

    :Parameters:

        **index** : :obj:`~int`


    :Returns:

        :obj:`~None`


