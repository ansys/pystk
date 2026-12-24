get_api_details
===============

.. py:function:: ansys.stk.extensions.api_doc.get_api_details(identifier: ~str, include_members: ~bool = False, member_contains: str | None = None) -> dict[str, Any]
    :canonical: ansys.stk.extensions.api_doc.get_api_details

    Return the documentation of one element of the PySTK API.

    An element is a class, an enumeration, a property, a method, or an enumeration member.

    :Parameters:

        **identifier** : :obj:`~str`
            The name of the element. Use the full id, such as
            ``ansys.stk.core.stkobjects.Satellite``, or a shorter name:

            - A leaf name, such as ``Satellite``, ``satellite``, or ``propagator_type``.
            - The end of an id, such as ``Satellite.propagator_type``.

            A name with a dot must match the end of an id. It never matches only its leaf name.
            The function ignores case, spaces around the text, and a trailing ``()`` or ``.``.

            If several elements match, the function keeps the elements with the best match:

            1. A match in the same case is better than a match in a different case.
            2. A class is better than an enumeration. An enumeration is better than a property
               or a method. A property or a method is better than an enumeration member.

            If more than one element is left, the result has ``candidates``. A class and an
            enumeration can have the same full name. Then their ids end with ``:class`` and
            ``:enumeration``.

        **include_members** : :obj:`~bool, default: False`
            Set to ``True`` to add the members of a class or an enumeration. Other kinds ignore
            this parameter.

            - For a class, ``members`` lists the properties, then the methods, that the class
              defines. Each entry has ``id``, ``signature``, and ``summary``.
            - For a class, ``inherited`` lists each ancestor that gives members. Each entry has
              ``from`` (the id of the ancestor) and ``count`` (the number of members). The count
              does not include a member that the class overrides.
            - For an enumeration, ``members`` lists the values. Each entry has ``id``, ``name``,
              and ``description``.

        **member_contains** : :obj:`~str, optional`
            Words to look for in the members, separated by spaces. When you set this parameter,
            the function also sets ``include_members``. Blank text has no effect.

            - A member is in the list when its name or its summary contains at least one word.
              The function ignores case.
            - Members with more words come first. Then come members with more words in the name.
            - A class also searches its inherited members. Each inherited member has
              ``inherited_from``, the id of the ancestor that defines it.
            - ``inherited`` still counts all inherited members.



    :Returns:

        :obj:`~dict`
            The result. Read ``found`` first.

            When ``found`` is ``True``, the result has these keys for every kind:

            - ``id``: the full id of the element.
            - ``kind``: ``class``, ``enumeration``, ``property``, ``method``, or ``enum_member``.
            - ``summary``: the first paragraph of the description.
            - ``description``: the complete description. This key is absent when it is the same
              as ``summary``.

            Each kind has more keys:

            - Class: ``parents``, ``provides``, ``available``, ``derived_classes`` (or
              ``implemented_by`` for an interface), ``returned_by``, and ``accepted_by``.
              ``available`` has ``members`` (the number of members that the class defines) and
              ``inherited_members``.
            - Enumeration: ``available`` (with ``members``), ``returned_by``, and ``accepted_by``.
            - Enumeration member: ``parent``, ``returned_by``, and ``accepted_by``.
            - Property: ``parent`` and ``signature``. The signature ends with ``(read-only)`` or
              ``(read-write)``.
            - Method: ``parent``, ``signature``, ``arguments``, and ``returns``.

            ``derived_classes``, ``implemented_by``, ``returned_by``, and ``accepted_by`` are
            absent when they are empty. ``returned_by`` and ``accepted_by`` list the ids of the
            members that return or accept the element.

            When ``found`` is ``False``, the result has ``identifier`` (the text that you gave,
            without surrounding spaces) and ``candidates``. ``candidates`` has up to five entries.
            Each entry has ``id``, ``kind``, and ``summary``. There are two cases:

            - The name matches more than one element. ``candidates`` lists these elements.
            - The name matches no element. ``candidates`` lists the most likely elements. The
              list is empty when there are none.


.. py:currentmodule:: get_api_details


Import detail
-------------

.. code-block:: python

    from ansys.stk.extensions.api_doc import get_api_details


