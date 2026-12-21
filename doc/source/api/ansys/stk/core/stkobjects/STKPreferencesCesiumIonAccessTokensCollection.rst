STKPreferencesCesiumIonAccessTokensCollection
=============================================

.. py:class:: ansys.stk.core.stkobjects.STKPreferencesCesiumIonAccessTokensCollection

   Class defining the cesium ion access token collection.

.. py:currentmodule:: STKPreferencesCesiumIonAccessTokensCollection

Overview
--------

.. tab-set::

    .. tab-item:: Methods

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesCesiumIonAccessTokensCollection.add`
              - Add a cesium ion access token.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesCesiumIonAccessTokensCollection.item`
              - Given an index, returns an STKPreferencesCesiumIonAccessToken interface.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesCesiumIonAccessTokensCollection.remove_at`
              - Remove an access token at given index.

    .. tab-item:: Properties

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesCesiumIonAccessTokensCollection._new_enum`
              - Enumerates through the collection.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesCesiumIonAccessTokensCollection.count`
              - The number of items in the collection.


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkobjects import STKPreferencesCesiumIonAccessTokensCollection


Property detail
---------------

.. py:property:: _new_enum
    :canonical: ansys.stk.core.stkobjects.STKPreferencesCesiumIonAccessTokensCollection._new_enum
    :type: EnumeratorProxy

    Enumerates through the collection.

.. py:property:: count
    :canonical: ansys.stk.core.stkobjects.STKPreferencesCesiumIonAccessTokensCollection.count
    :type: int

    The number of items in the collection.

Method detail
-------------

.. py:method:: add(self, name: str, value: str) -> STKPreferencesCesiumIonAccessToken
    :canonical: ansys.stk.core.stkobjects.STKPreferencesCesiumIonAccessTokensCollection.add

    Add a cesium ion access token.

    :Parameters:

        **name** : :obj:`~str`

        **value** : :obj:`~str`


    :Returns:

        :obj:`~STKPreferencesCesiumIonAccessToken`

.. py:method:: item(self, index: int) -> STKPreferencesCesiumIonAccessToken
    :canonical: ansys.stk.core.stkobjects.STKPreferencesCesiumIonAccessTokensCollection.item

    Given an index, returns an STKPreferencesCesiumIonAccessToken interface.

    :Parameters:

        **index** : :obj:`~int`


    :Returns:

        :obj:`~STKPreferencesCesiumIonAccessToken`

.. py:method:: remove_at(self, index: int) -> None
    :canonical: ansys.stk.core.stkobjects.STKPreferencesCesiumIonAccessTokensCollection.remove_at

    Remove an access token at given index.

    :Parameters:

        **index** : :obj:`~int`


    :Returns:

        :obj:`~None`


