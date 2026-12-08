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

                Parameters
                ----------
                time_step : float

            * - :py:attr:`~ansys.stk.core.experimental.jupyterwidgets.WidgetBase.get_frame`
              - Get the current rendered frame.

                Returns
                -------
                numpy.ndarray

            * - :py:attr:`~ansys.stk.core.experimental.jupyterwidgets.WidgetBase.handle_event`
              - Process a remote frame buffer input event.

                Parameters
                ----------
                event : dict

            * - :py:attr:`~ansys.stk.core.experimental.jupyterwidgets.WidgetBase.set_title`
              - Set the widget title.

                Parameters
                ----------
                title : str

            * - :py:attr:`~ansys.stk.core.experimental.jupyterwidgets.WidgetBase.show`
              - Display the widget.

                Parameters
                ----------
                in_sidecar : bool, optional

                **snapshot_kwargs : dict


                Returns
                -------
                WidgetBase or None


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.experimental.jupyterwidgets import WidgetBase


Method detail
-------------

.. py:method:: animate(self, time_step)
    :canonical: ansys.stk.core.experimental.jupyterwidgets.WidgetBase.animate

    Start forward animation using the specified time step.

    Parameters
    ----------
    time_step : float


.. py:method:: get_frame(self)
    :canonical: ansys.stk.core.experimental.jupyterwidgets.WidgetBase.get_frame

    Get the current rendered frame.

    Returns
    -------
    numpy.ndarray


.. py:method:: handle_event(self, event)
    :canonical: ansys.stk.core.experimental.jupyterwidgets.WidgetBase.handle_event

    Process a remote frame buffer input event.

    Parameters
    ----------
    event : dict


.. py:method:: set_title(self, title)
    :canonical: ansys.stk.core.experimental.jupyterwidgets.WidgetBase.set_title

    Set the widget title.

    Parameters
    ----------
    title : str


.. py:method:: show(self, in_sidecar)
    :canonical: ansys.stk.core.experimental.jupyterwidgets.WidgetBase.show

    Display the widget.

    Parameters
    ----------
    in_sidecar : bool, optional

    **snapshot_kwargs : dict


    Returns
    -------
    WidgetBase or None



