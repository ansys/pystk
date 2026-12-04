Plugin component lifecycle
##########################

A plugin component participates in a larger STK computation. When the
computation needs the plugin, STK loads the Python implementation and creates
an instance of its plugin class. STK then calls the instance according to the
interface defined by the selected :doc:`plugin point <plugin-points>`.

Initialize and free a plugin
============================

Plugin-point interfaces commonly define an ``init()`` callback. STK calls it
when the computational process starts. Use this callback for operations that
should occur only once during a computation, such as opening a data source or
a file used for logging.

Return ``True`` from ``init()`` to indicate that the plugin is ready. If it
returns ``False``, STK does not consider the plugin enabled and writes a
message to the Message Viewer.

At the end of the computational process, STK commonly calls ``free()``. Use
this callback to release resources opened during initialization and to discard
references to the :doc:`site interface <site-interface>` and objects obtained
from it.

Handle computational events
============================

STK calls a plugin at well-defined events in a computational cycle. Each
plugin point defines its own events. For example,
:py:class:`~ansys.stk.core.plugins.hpopplugin.IAsHpopPlugin` defines these
callbacks:

``pre_propagate()``
    Called immediately before propagation starts.

``pre_next_step()``
    Called immediately before a new integration step is attempted.

``evaluate()``
    Called for each force-model evaluation.

``post_evaluate()``
    Called after ``evaluate()`` for each force-model evaluation.

``post_propagate()``
    Called after the final propagation step.

Modify a computation
====================

A plugin obtains inputs and supplies outputs through the objects that STK
passes to its callbacks. With the exception of callbacks such as ``free()``,
an event callback generally receives a result object that exposes the data
relevant to that event.

For example, the ``evaluate()`` callback of
:py:class:`~ansys.stk.core.plugins.hpopplugin.IAsHpopPlugin` receives an
:py:class:`~ansys.stk.core.plugins.hpopplugin.IAsHpopPluginResultEval` object.
This object provides force-model inputs and methods for adding acceleration or
otherwise modifying supported outputs.

The outputs exposed by a result interface define the purpose and limits of a
callback. Result interfaces also provide the inputs commonly required to
compute those outputs. A plugin can obtain additional inputs through the
:doc:`site interface <site-interface>` received by ``init()``.

Handle errors
=============

A callback that returns a Boolean value must return ``True`` to indicate
success. Return ``False`` when the callback cannot complete. STK writes an
error message to the Message Viewer and stops calling that callback for the
plugin. STK can continue to call other supported callbacks when appropriate.
