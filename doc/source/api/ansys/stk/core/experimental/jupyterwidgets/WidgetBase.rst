WidgetBase
==========

.. py:class:: ansys.stk.core.experimental.jupyterwidgets.WidgetBase

   RemoteFrameBuffer

   Base class for Jupyter controls.

.. py:currentmodule:: WidgetBase


Overview
--------

.. tab-set::

    .. tab-item:: Methods

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.experimental.jupyterwidgets.WidgetBase.animate`
              - Start forward animation using the specified time step.
            * - :py:attr:`~ansys.stk.core.experimental.jupyterwidgets.WidgetBase.get_frame`
              - Get the current rendered frame.
            * - :py:attr:`~ansys.stk.core.experimental.jupyterwidgets.WidgetBase.handle_event`
              - Process a remote frame buffer input event.
            * - :py:attr:`~ansys.stk.core.experimental.jupyterwidgets.WidgetBase.set_title`
              - Set the widget title.
            * - :py:attr:`~ansys.stk.core.experimental.jupyterwidgets.WidgetBase.show`
              - Display the widget.

Import detail
-------------

.. code-block:: python

    from ansys.stk.core.experimental.jupyterwidgets import WidgetBase


Method detail
-------------

.. py:method:: animate(self, time_step)
    :canonical: ansys.stk.core.experimental.jupyterwidgets.WidgetBase.animate

    Start forward animation using the specified time step.

    :param time_step: Time between animation frames.
    :type time_step: float

.. py:method:: get_frame(self)
    :canonical: ansys.stk.core.experimental.jupyterwidgets.WidgetBase.get_frame

    Get the current rendered frame.

    :returns: RGB image data for the current frame.
    :rtype: numpy.ndarray

.. py:method:: handle_event(self, event)
    :canonical: ansys.stk.core.experimental.jupyterwidgets.WidgetBase.handle_event

    Process a remote frame buffer input event.

    :param event: Event data produced by the Jupyter remote frame buffer.
    :type event: dict

.. py:method:: set_title(self, title)
    :canonical: ansys.stk.core.experimental.jupyterwidgets.WidgetBase.set_title

    Set the widget title.

    :param title: Title to display for the widget.
    :type title: str

.. py:method:: show(self, in_sidecar)
    :canonical: ansys.stk.core.experimental.jupyterwidgets.WidgetBase.show

    Display the widget.

    :param in_sidecar: Whether to display the widget in a Jupyter sidecar.
    :type in_sidecar: bool, optional
    :param \*\*snapshot_kwargs: Options reserved for snapshot rendering.
    :type \*\*snapshot_kwargs: dict

    :returns: This widget when displayed inline, otherwise ``None``.
    :rtype: WidgetBase or None


