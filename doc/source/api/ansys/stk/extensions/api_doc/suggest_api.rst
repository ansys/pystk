suggest_api
===========

.. py:function:: ansys.stk.extensions.api_doc.suggest_api(words: list[str] | str, limit: ~int = 10, kinds: list[str] | None = None, module: str | None = None) -> list[dict[str, Any]]
    :canonical: ansys.stk.extensions.api_doc.suggest_api

    Search the PySTK API documentation by keyword.

    Use this function to find the id of an element. Then give the id to
    ``get_api_details`` to get the complete documentation.

    :Parameters:

        **words** : :obj:`~list of str or str`
            The words to look for. Use a list, such as ``["propagator", "type"]``, or one string,
            such as ``"propagator type"``. Both forms give the same result.

            The function splits an identifier, such as ``PropagatorType``, into words. It
            ignores common words such as ``the`` and ``of``, and the words ``ansys``, ``stk``,
            and ``core``. An element matches when it contains at least one word. An element with
            more words ranks higher.

            The function puts the elements that the words name before all other matches:

            - One word names the elements with that full id, that end of an id (such as
              ``Satellite.propagator_type``), or that leaf name. A leaf name can have the
              CamelCase or the snake_case form. The function ignores case.
            - Several words name the elements with a leaf name that the words spell. The words
              ``propagator type`` spell ``PropagatorType`` and ``propagator_type``.
            - Among these elements, a class comes first, then an enumeration, then a property
              or a method, then an enumeration member.

        **limit** : :obj:`~int, default: 10`
            The maximum number of hits to return.

        **kinds** : :obj:`~list of str, optional`
            Return only elements of these kinds: ``class``, ``enumeration``, ``property``,
            ``method``, or ``enum_member``. ``None`` or an empty list returns all kinds.

        **module** : :obj:`~str, optional`
            Return only elements whose id contains this dotted segment, such as ``stkobjects``.
            The function ignores case. A class name also works. Then the function returns the
            class and its members. ``None`` or blank text has no effect. The filter applies
            before ``limit``.



    :Returns:

        :obj:`~list of dict`
            The hits, best first. Each hit has these keys:

            - ``id``, ``kind``, and ``summary``, for every hit.
            - ``parent``, for a property, a method, and an enumeration member.
            - ``signature``, for a property and a method.

            The list is empty when no word is searchable or when ``limit`` is zero or less.

    :Raises:

        :obj:`~ValueError`
            ``kinds`` has a value that is not one of the kinds above.

.. py:currentmodule:: suggest_api


Import detail
-------------

.. code-block:: python

    from ansys.stk.extensions.api_doc import suggest_api


