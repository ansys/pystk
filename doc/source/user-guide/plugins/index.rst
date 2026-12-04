PySTK plugins
#############

PySTK plugin components provide a way to incorporate custom, nongeneric
modeling into STK computations. A plugin is a Python class that STK calls at
defined events during a computation. The plugin can add considerations to the
computation or modify supported parameters.

The available plugin points cover computations such as access constraints,
orbit propagation, Astrogator searches, radar, communications, and Analysis
Workbench components. Each plugin point defines the interface that a plugin
implements, the callbacks that STK invokes, and the data that the callbacks can
read or modify.

Python plugins are convenient for developing and iterating on a model because
the implementation can be edited without compiling a binary component. A
plugin can also be inspected and debugged with standard Python development
tools. For performance-sensitive computations, account for the cost of Python
code in callbacks that STK might invoke many times.

The following topics describe the common PySTK plugin model. Consult the API
reference for the complete members available at a particular plugin point.

.. toctree::
   :maxdepth: 2

   plugin-points
   key-interfaces
   site-interface
   component-lifecycle
   access-constraint-lifecycle
   parameter-data
   plugin-example
