ScenarioFont
============

.. py:class:: ansys.stk.core.stkobjects.ScenarioFont

   Font properties for Scenario Graphics.

.. py:currentmodule:: ScenarioFont

Overview
--------

.. tab-set::

    .. tab-item:: Methods

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.ScenarioFont.is_font_available`
              - Return whether the specified font is installed in the system.

    .. tab-item:: Properties

        .. list-table::
            :header-rows: 0
            :widths: auto

            * - :py:attr:`~ansys.stk.core.stkobjects.ScenarioFont.available_fonts`
              - Names of fonts installed in the system.
            * - :py:attr:`~ansys.stk.core.stkobjects.ScenarioFont.bold`
              - Specify whether the font is bold.
            * - :py:attr:`~ansys.stk.core.stkobjects.ScenarioFont.italic`
              - Specify whether the font is italic.
            * - :py:attr:`~ansys.stk.core.stkobjects.ScenarioFont.name`
              - Get or set the font name.
            * - :py:attr:`~ansys.stk.core.stkobjects.ScenarioFont.point_size`
              - Font size in points.


Import detail
-------------

.. code-block:: python

    from ansys.stk.core.stkobjects import ScenarioFont


Property detail
---------------

.. py:property:: available_fonts
    :canonical: ansys.stk.core.stkobjects.ScenarioFont.available_fonts
    :type: list

    Names of fonts installed in the system.

.. py:property:: bold
    :canonical: ansys.stk.core.stkobjects.ScenarioFont.bold
    :type: bool

    Specify whether the font is bold.

.. py:property:: italic
    :canonical: ansys.stk.core.stkobjects.ScenarioFont.italic
    :type: bool

    Specify whether the font is italic.

.. py:property:: name
    :canonical: ansys.stk.core.stkobjects.ScenarioFont.name
    :type: str

    Get or set the font name.

.. py:property:: point_size
    :canonical: ansys.stk.core.stkobjects.ScenarioFont.point_size
    :type: ScenarioPointSize

    Font size in points.

Method detail
-------------

.. py:method:: is_font_available(self, name: str) -> bool
    :canonical: ansys.stk.core.stkobjects.ScenarioFont.is_font_available

    Return whether the specified font is installed in the system.

    :Parameters:

        **name** : :obj:`~str`


    :Returns:

        :obj:`~bool`


