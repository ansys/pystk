STKPreferencesStandardObjectDataService
=======================================

.. py:class:: ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataService

   Class defining an standard object data item.

.. py:currentmodule:: STKPreferencesStandardObjectDataService

Overview
--------

.. tab-set::

    .. tab-item:: Methods

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataService.set_standard_object_connection_info`
              - Set the Standard Object Data connection info.

    .. tab-item:: Properties

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataService.description`
              - Get or set service description.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataService.host`
              - Get service host.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataService.is_active`
              - Enable/disable service active status.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataService.name`
              - Get or set service name.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataService.path`
              - Get service path.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataService.port`
              - Get service port.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataService.scheme`
              - Get service Scheme.


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkobjects import STKPreferencesStandardObjectDataService


Property detail
---------------

.. py:property:: description
    :canonical: ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataService.description
    :type: str

    Get or set service description.

.. py:property:: host
    :canonical: ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataService.host
    :type: str

    Get service host.

.. py:property:: is_active
    :canonical: ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataService.is_active
    :type: bool

    Enable/disable service active status.

.. py:property:: name
    :canonical: ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataService.name
    :type: str

    Get or set service name.

.. py:property:: path
    :canonical: ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataService.path
    :type: str

    Get service path.

.. py:property:: port
    :canonical: ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataService.port
    :type: int

    Get service port.

.. py:property:: scheme
    :canonical: ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataService.scheme
    :type: str

    Get service Scheme.

Method detail
-------------

.. py:method:: set_standard_object_connection_info(self, scheme: str, port: int, host: str, path: str) -> None
    :canonical: ansys.stk.core.stkobjects.STKPreferencesStandardObjectDataService.set_standard_object_connection_info

    Set the Standard Object Data connection info.

    :Parameters:

        **scheme** : :obj:`~str`

        **port** : :obj:`~int`

        **host** : :obj:`~str`

        **path** : :obj:`~str`


    :Returns:

        :obj:`~None`


