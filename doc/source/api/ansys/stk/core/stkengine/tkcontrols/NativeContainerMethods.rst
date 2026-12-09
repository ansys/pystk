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
            * - :py:attr:`~ansys.stk.core.stkengine.tkcontrols.NativeContainerMethods.create_container`
              - Create a native STK control container.
            * - :py:attr:`~ansys.stk.core.stkengine.tkcontrols.NativeContainerMethods.detach_container`
              - Detach a native container from its window.
            * - :py:attr:`~ansys.stk.core.stkengine.tkcontrols.NativeContainerMethods.get_unknown`
              - Get the IUnknown pointer for a native container.
            * - :py:attr:`~ansys.stk.core.stkengine.tkcontrols.NativeContainerMethods.release_container`
              - Release a native container.
            * - :py:attr:`~ansys.stk.core.stkengine.tkcontrols.NativeContainerMethods.resize_container`
              - Resize a native container.

Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkengine.tkcontrols import NativeContainerMethods


Method detail
-------------

.. py:method:: attach_container(self, container, winid, display)
    :canonical: ansys.stk.core.stkengine.tkcontrols.NativeContainerMethods.attach_container

    Attach a native container to a window.

    :param container: Pointer to the native container.
    :type container: int
    :param winid: Native window identifier.
    :type winid: int
    :param display: Pointer to the native display.
    :type display: int

.. py:method:: create_container(self, progid)
    :canonical: ansys.stk.core.stkengine.tkcontrols.NativeContainerMethods.create_container

    Create a native STK control container.

    :param progid: Programmatic identifier for the STK control.
    :type progid: str

    :returns: Pointer to the native container.
    :rtype: ctypes.c_void_p

.. py:method:: detach_container(self, container)
    :canonical: ansys.stk.core.stkengine.tkcontrols.NativeContainerMethods.detach_container

    Detach a native container from its window.

    :param container: Pointer to the native container.
    :type container: int

.. py:method:: get_unknown(self, container)
    :canonical: ansys.stk.core.stkengine.tkcontrols.NativeContainerMethods.get_unknown

    Get the IUnknown pointer for a native container.

    :param container: Pointer to the native container.
    :type container: int

    :returns: Pointer to the container's IUnknown interface.
    :rtype: ctypes.c_void_p

.. py:method:: release_container(self, container)
    :canonical: ansys.stk.core.stkengine.tkcontrols.NativeContainerMethods.release_container

    Release a native container.

    :param container: Pointer to the native container.
    :type container: int

.. py:method:: resize_container(self, container, x, y, width, height)
    :canonical: ansys.stk.core.stkengine.tkcontrols.NativeContainerMethods.resize_container

    Resize a native container.

    :param container: Pointer to the native container.
    :type container: int
    :param x: Horizontal position of the container.
    :type x: int
    :param y: Vertical position of the container.
    :type y: int
    :param width: Width of the container.
    :type width: int
    :param height: Height of the container.
    :type height: int


