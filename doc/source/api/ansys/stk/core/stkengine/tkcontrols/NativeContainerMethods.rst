NativeContainerMethods
======================

.. py:class:: ansys.stk.core.stkengine.tkcontrols.NativeContainerMethods



   Provide support for STK Engine controls (map, globe, graphics analysis).

.. py:currentmodule:: NativeContainerMethods


Overview
--------

.. tab-set::

    .. tab-item:: Methods

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkengine.tkcontrols.NativeContainerMethods.attach_container`
              - Attach a native container to a window.

                Parameters
                ----------
                container : int

                winid : int

                display : int

            * - :py:attr:`~ansys.stk.core.stkengine.tkcontrols.NativeContainerMethods.create_container`
              - Create a native STK control container.

                Parameters
                ----------
                progid : str


                Returns
                -------
                ctypes.c_void_p

            * - :py:attr:`~ansys.stk.core.stkengine.tkcontrols.NativeContainerMethods.detach_container`
              - Detach a native container from its window.

                Parameters
                ----------
                container : int

            * - :py:attr:`~ansys.stk.core.stkengine.tkcontrols.NativeContainerMethods.get_unknown`
              - Get the IUnknown pointer for a native container.

                Parameters
                ----------
                container : int


                Returns
                -------
                ctypes.c_void_p

            * - :py:attr:`~ansys.stk.core.stkengine.tkcontrols.NativeContainerMethods.release_container`
              - Release a native container.

                Parameters
                ----------
                container : int

            * - :py:attr:`~ansys.stk.core.stkengine.tkcontrols.NativeContainerMethods.resize_container`
              - Resize a native container.

                Parameters
                ----------
                container : int

                x : int

                y : int

                width : int

                height : int


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkengine.tkcontrols import NativeContainerMethods


Method detail
-------------

.. py:method:: attach_container(self, container, winid, display)
    :canonical: ansys.stk.core.stkengine.tkcontrols.NativeContainerMethods.attach_container

    Attach a native container to a window.

    Parameters
    ----------
    container : int

    winid : int

    display : int


.. py:method:: create_container(self, progid)
    :canonical: ansys.stk.core.stkengine.tkcontrols.NativeContainerMethods.create_container

    Create a native STK control container.

    Parameters
    ----------
    progid : str


    Returns
    -------
    ctypes.c_void_p


.. py:method:: detach_container(self, container)
    :canonical: ansys.stk.core.stkengine.tkcontrols.NativeContainerMethods.detach_container

    Detach a native container from its window.

    Parameters
    ----------
    container : int


.. py:method:: get_unknown(self, container)
    :canonical: ansys.stk.core.stkengine.tkcontrols.NativeContainerMethods.get_unknown

    Get the IUnknown pointer for a native container.

    Parameters
    ----------
    container : int


    Returns
    -------
    ctypes.c_void_p


.. py:method:: release_container(self, container)
    :canonical: ansys.stk.core.stkengine.tkcontrols.NativeContainerMethods.release_container

    Release a native container.

    Parameters
    ----------
    container : int


.. py:method:: resize_container(self, container, x, y, width, height)
    :canonical: ansys.stk.core.stkengine.tkcontrols.NativeContainerMethods.resize_container

    Resize a native container.

    Parameters
    ----------
    container : int

    x : int

    y : int

    width : int

    height : int



