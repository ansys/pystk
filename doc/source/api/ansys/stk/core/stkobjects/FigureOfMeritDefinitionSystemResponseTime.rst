FigureOfMeritDefinitionSystemResponseTime
=========================================

.. py:class:: ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime

   Bases: :py:class:`~ansys.stk.core.stkobjects.IFigureOfMeritDefinitionCompute`, :py:class:`~ansys.stk.core.stkobjects.IFigureOfMeritDefinition`

   System Response Time Figure of Merit.

.. py:currentmodule:: FigureOfMeritDefinitionSystemResponseTime

Overview
--------

.. tab-set::

    .. tab-item:: Properties

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.allow_forward_crosslink`
              - Determine if a single cross-link between assets is allowed to be used to minimize the response time.
            * - :py:attr:`~ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.collection_time`
              - Do not use this property, as it is deprecated. Amount of time required for data collection. Value is in seconds.
            * - :py:attr:`~ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.collection_time2`
              - Amount of time required for data collection. Uses Time Dimension.
            * - :py:attr:`~ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.command_prep_time2`
              - Amount of time required for command preparation. Uses Time Dimension.
            * - :py:attr:`~ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.command_preparation_time`
              - Do not use this property, as it is deprecated. Amount of time required for command preparation. Value is in seconds.
            * - :py:attr:`~ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.command_station_path`
              - Instance path for the commanding object. NONE can be used to clear the commanding object.
            * - :py:attr:`~ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.commanding_time`
              - Do not use this property, as it is deprecated. Amount of time required for transmission of the prepared command from the CommandStation to the assets. Value is in seconds.
            * - :py:attr:`~ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.commanding_time2`
              - Amount of time required for transmission of the prepared command from the CommandStation to the assets. Uses Time Dimension.
            * - :py:attr:`~ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.downlink_time`
              - Do not use this property, as it is deprecated. Amount of time required for transmission of the collected data from the assets to the ReceiveStation. Value is in seconds.
            * - :py:attr:`~ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.downlink_time2`
              - Amount of time required for transmission of the collected data from the assets to the ReceiveStation. Uses Time Dimension.
            * - :py:attr:`~ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.post_collection_time`
              - Do not use this property, as it is deprecated. Amount of time required from asset collection until data can be transmitted to the ReceiveStation. Value is in seconds.
            * - :py:attr:`~ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.post_collection_time2`
              - Amount of time required from asset collection until data can be transmitted to the ReceiveStation. Uses Time Dimension.
            * - :py:attr:`~ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.pre_collection_time`
              - Do not use this property, as it is deprecated. Amount of time required from receipt of commanding until a collection can be performed by the assets. Value is in seconds.
            * - :py:attr:`~ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.pre_collection_time2`
              - Amount of time required from receipt of commanding until a collection can be performed by the assets. Uses Time Dimension.
            * - :py:attr:`~ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.receive_station_path`
              - Instance path for the receiving object. NONE can be used to clear the receiving object.
            * - :py:attr:`~ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.time_step`
              - Do not use this property, as it is deprecated. The value to be used during the computation of satisfaction intervals. Value is in seconds.
            * - :py:attr:`~ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.time_step2`
              - The value to be used during the computation of satisfaction intervals. Uses Time Dimension.


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkobjects import FigureOfMeritDefinitionSystemResponseTime


Property detail
---------------

.. py:property:: allow_forward_crosslink
    :canonical: ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.allow_forward_crosslink
    :type: bool

    Determine if a single cross-link between assets is allowed to be used to minimize the response time.

.. py:property:: collection_time
    :canonical: ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.collection_time
    :type: float

    Do not use this property, as it is deprecated. Amount of time required for data collection. Value is in seconds.

.. py:property:: collection_time2
    :canonical: ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.collection_time2
    :type: float

    Amount of time required for data collection. Uses Time Dimension.

.. py:property:: command_prep_time2
    :canonical: ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.command_prep_time2
    :type: float

    Amount of time required for command preparation. Uses Time Dimension.

.. py:property:: command_preparation_time
    :canonical: ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.command_preparation_time
    :type: float

    Do not use this property, as it is deprecated. Amount of time required for command preparation. Value is in seconds.

.. py:property:: command_station_path
    :canonical: ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.command_station_path
    :type: str

    Instance path for the commanding object. NONE can be used to clear the commanding object.

.. py:property:: commanding_time
    :canonical: ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.commanding_time
    :type: float

    Do not use this property, as it is deprecated. Amount of time required for transmission of the prepared command from the CommandStation to the assets. Value is in seconds.

.. py:property:: commanding_time2
    :canonical: ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.commanding_time2
    :type: float

    Amount of time required for transmission of the prepared command from the CommandStation to the assets. Uses Time Dimension.

.. py:property:: downlink_time
    :canonical: ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.downlink_time
    :type: float

    Do not use this property, as it is deprecated. Amount of time required for transmission of the collected data from the assets to the ReceiveStation. Value is in seconds.

.. py:property:: downlink_time2
    :canonical: ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.downlink_time2
    :type: float

    Amount of time required for transmission of the collected data from the assets to the ReceiveStation. Uses Time Dimension.

.. py:property:: post_collection_time
    :canonical: ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.post_collection_time
    :type: float

    Do not use this property, as it is deprecated. Amount of time required from asset collection until data can be transmitted to the ReceiveStation. Value is in seconds.

.. py:property:: post_collection_time2
    :canonical: ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.post_collection_time2
    :type: float

    Amount of time required from asset collection until data can be transmitted to the ReceiveStation. Uses Time Dimension.

.. py:property:: pre_collection_time
    :canonical: ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.pre_collection_time
    :type: float

    Do not use this property, as it is deprecated. Amount of time required from receipt of commanding until a collection can be performed by the assets. Value is in seconds.

.. py:property:: pre_collection_time2
    :canonical: ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.pre_collection_time2
    :type: float

    Amount of time required from receipt of commanding until a collection can be performed by the assets. Uses Time Dimension.

.. py:property:: receive_station_path
    :canonical: ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.receive_station_path
    :type: str

    Instance path for the receiving object. NONE can be used to clear the receiving object.

.. py:property:: time_step
    :canonical: ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.time_step
    :type: float

    Do not use this property, as it is deprecated. The value to be used during the computation of satisfaction intervals. Value is in seconds.

.. py:property:: time_step2
    :canonical: ansys.stk.core.stkobjects.FigureOfMeritDefinitionSystemResponseTime.time_step2
    :type: float

    The value to be used during the computation of satisfaction intervals. Uses Time Dimension.


