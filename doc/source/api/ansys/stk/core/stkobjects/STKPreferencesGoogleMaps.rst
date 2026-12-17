STKPreferencesGoogleMaps
========================

.. py:class:: ansys.stk.core.stkobjects.STKPreferencesGoogleMaps

   Allow configuring Google Maps preferences.

.. py:currentmodule:: STKPreferencesGoogleMaps

Overview
--------

.. tab-set::

    .. tab-item:: Methods

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesGoogleMaps.update_google_maps_settings`
              - Update Google Maps settings.

    .. tab-item:: Properties

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesGoogleMaps.api_key`
              - Get the api key.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesGoogleMaps.end_point_url`
              - Get the end point url.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesGoogleMaps.server`
              - Get the server.


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkobjects import STKPreferencesGoogleMaps


Property detail
---------------

.. py:property:: api_key
    :canonical: ansys.stk.core.stkobjects.STKPreferencesGoogleMaps.api_key
    :type: str

    Get the api key.

.. py:property:: end_point_url
    :canonical: ansys.stk.core.stkobjects.STKPreferencesGoogleMaps.end_point_url
    :type: str

    Get the end point url.

.. py:property:: server
    :canonical: ansys.stk.core.stkobjects.STKPreferencesGoogleMaps.server
    :type: str

    Get the server.

Method detail
-------------

.. py:method:: update_google_maps_settings(self, server: str, end_point_url: str, api_key: str) -> None
    :canonical: ansys.stk.core.stkobjects.STKPreferencesGoogleMaps.update_google_maps_settings

    Update Google Maps settings.

    :Parameters:

        **server** : :obj:`~str`

        **end_point_url** : :obj:`~str`

        **api_key** : :obj:`~str`


    :Returns:

        :obj:`~None`


