STKPreferencesGrpcServer
========================

.. py:class:: ansys.stk.core.stkobjects.STKPreferencesGrpcServer

   Allow configuring gRPPC server preferences.

.. py:currentmodule:: STKPreferencesGrpcServer

Overview
--------

.. tab-set::

    .. tab-item:: Properties

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesGrpcServer.allow_remote_connections`
              - Allow connections from other machines.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesGrpcServer.authentication_mode`
              - Get or set gRPC server authentication mode.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesGrpcServer.enable_server`
              - Enable/disable gRPC server.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesGrpcServer.host`
              - The gRPC Host.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesGrpcServer.port`
              - The gRPC Port.
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesGrpcServer.tls_root_cert_file`
              - Get or set the filepath to the server certificate authentication file for mTLS authentication. (e.g. ca.crt)
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesGrpcServer.tls_server_cert_file`
              - Get or set the filepath to the server certificate file for mTLS authentication. (e.g. server.crt)
            * - :py:attr:`~ansys.stk.core.stkobjects.STKPreferencesGrpcServer.tls_server_key_file`
              - Get or set sets the filepath to the server key file for mTLS authentication. (e.g. server.key)


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkobjects import STKPreferencesGrpcServer


Property detail
---------------

.. py:property:: allow_remote_connections
    :canonical: ansys.stk.core.stkobjects.STKPreferencesGrpcServer.allow_remote_connections
    :type: bool

    Allow connections from other machines.

.. py:property:: authentication_mode
    :canonical: ansys.stk.core.stkobjects.STKPreferencesGrpcServer.authentication_mode
    :type: STKGrpcAuthenticationMode

    Get or set gRPC server authentication mode.

.. py:property:: enable_server
    :canonical: ansys.stk.core.stkobjects.STKPreferencesGrpcServer.enable_server
    :type: bool

    Enable/disable gRPC server.

.. py:property:: host
    :canonical: ansys.stk.core.stkobjects.STKPreferencesGrpcServer.host
    :type: str

    The gRPC Host.

.. py:property:: port
    :canonical: ansys.stk.core.stkobjects.STKPreferencesGrpcServer.port
    :type: int

    The gRPC Port.

.. py:property:: tls_root_cert_file
    :canonical: ansys.stk.core.stkobjects.STKPreferencesGrpcServer.tls_root_cert_file
    :type: str

    Get or set the filepath to the server certificate authentication file for mTLS authentication. (e.g. ca.crt)

.. py:property:: tls_server_cert_file
    :canonical: ansys.stk.core.stkobjects.STKPreferencesGrpcServer.tls_server_cert_file
    :type: str

    Get or set the filepath to the server certificate file for mTLS authentication. (e.g. server.crt)

.. py:property:: tls_server_key_file
    :canonical: ansys.stk.core.stkobjects.STKPreferencesGrpcServer.tls_server_key_file
    :type: str

    Get or set sets the filepath to the server key file for mTLS authentication. (e.g. server.key)


