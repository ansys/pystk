Key interfaces
##############

Each plugin point exposes interfaces specific to its computation. The inputs
and outputs available to a callback depend on that plugin point and are
provided through callback arguments.

Access constraint plugin interfaces
===================================

An access constraint plugin implements
:py:class:`~ansys.stk.core.plugins.accessconstraintplugin.IAccessConstraintPlugin`.
STK supplies separate interfaces for registration, lifecycle events, and the
objects in an access computation.

.. mermaid::

   classDiagram
       class IAccessConstraintPlugin {
           +display_name
           +register(result)
           +init(site) bool
           +pre_compute(result) bool
           +evaluate(result, base_data, target_data) bool
           +post_compute(result) bool
           +free()
       }
       class IAccessConstraintPluginResultRegister {
           +base_dependency
           +base_object_type
           +configuration_directory
           +dimension
           +install_directory
           +max_relative_motion
           +max_time_step
           +min_value
           +max_value
           +target_dependency
           +weight
           +add_target(type)
           +clear_targets()
           +message(msg_type, message)
           +object_type_name(type)
           +register()
           +reset(result)
           +targets(result)
       }
       class IAccessConstraintPluginResultPreCompute {
           +base
           +target
       }
       class IAccessConstraintPluginResultEval {
           +aberration_type
           +is_light_time_delay_considered
           +light_path_range
           +light_time_delay
           +light_time_delay_frame
           +max_relative_motion
           +step_size
           +value
           +date_elements()
           +date_elements_array(scale)
           +date_string(date_abbrv)
           +day_count()
           +day_count_array(scale)
       }
       class IAccessConstraintPluginResultPostCompute {
           +base
           +target
       }
       class IAccessConstraintPluginObjectData {
           +central_body_name
           +descriptor
           +geometry_mask
           +is_clock_host
           +is_refraction_computed
           +signal_sense
           +acceleration(type)
           +acceleration_array(frame)
           +altitude(alt_ref)
           +angular_velocity()
           +angular_velocity_array(frame)
           +apparent_sun_position()
           +apparent_sun_position_array(frame)
           +attitude()
           +attitude_array(frame)
           +date_elements()
           +date_elements_array(scale)
           +date_string(date_abbrv)
           +day_count()
           +day_count_array(scale)
           +lat_lon_altitude()
           +lat_lon_altitude_array()
           +position()
           +position_array(frame)
           +range(type)
           +relative_acceleration()
           +relative_acceleration_array(type, frame)
           +relative_position()
           +relative_position_array(type, frame)
           +relative_velocity()
           +relative_velocity_array(type, frame)
           +velocity()
           +velocity_array(frame)
       }
       class IAccessConstraintPluginObjectDescriptor {
           +calc_tool_provider
           +central_body_name
           +is_valid
           +long_description
           +object_path
           +object_type
           +short_description
           +vector_tool_provider
       }
       class IAnalysisWorkbenchPluginProvider {
           +source_name_default
           +configure_angle(...)
           +configure_angle_with_rate(...)
           +configure_axes(...)
           +configure_axes_with_rate(...)
           +configure_point(...)
           +configure_point_with_rate(...)
           +configure_system(...)
           +configure_system_with_rate(...)
           +configure_vector(...)
           +configure_vector_with_rate(...)
       }
       class IAnalysisWorkbenchPluginCalcProvider {
           +source_name_default
           +get_calc_parameter_set(...)
           +get_calc_parameter_set_with_rate(...)
           +get_calc_scalar(...)
           +get_calc_scalar_with_rate(...)
       }

       IAccessConstraintPlugin ..> IAccessConstraintPluginResultRegister : register
       IAccessConstraintPlugin ..> IAccessConstraintPluginResultPreCompute : pre_compute
       IAccessConstraintPlugin ..> IAccessConstraintPluginResultEval : evaluate
       IAccessConstraintPlugin ..> IAccessConstraintPluginResultPostCompute : post_compute
       IAccessConstraintPlugin ..> IAccessConstraintPluginObjectData : evaluate
       IAccessConstraintPluginObjectData --> IAccessConstraintPluginObjectDescriptor : descriptor
       IAccessConstraintPluginResultPreCompute --> IAccessConstraintPluginObjectDescriptor : base, target
       IAccessConstraintPluginResultPostCompute --> IAccessConstraintPluginObjectDescriptor : base, target
       IAccessConstraintPluginObjectDescriptor --> IAnalysisWorkbenchPluginProvider : vector_tool_provider
       IAccessConstraintPluginObjectDescriptor --> IAnalysisWorkbenchPluginCalcProvider : calc_tool_provider

For example, the
:py:meth:`~ansys.stk.core.plugins.accessconstraintplugin.IAccessConstraintPlugin.evaluate`
callback receives an
:py:class:`~ansys.stk.core.plugins.accessconstraintplugin.IAccessConstraintPluginResultEval`
object for setting the resulting metric. It also receives
:py:class:`~ansys.stk.core.plugins.accessconstraintplugin.IAccessConstraintPluginObjectData`
objects that provide data about the base and target objects.

Common supporting interfaces
============================

Supporting interfaces provide capabilities shared by multiple plugin points:

- A :doc:`site interface <site-interface>` provides application services and
  access to the STK object model.
- :py:class:`~ansys.stk.core.plugins.utplugin.IUtPluginLicensing` supports
  license checks.
- :py:class:`~ansys.stk.core.plugins.utplugin.IUtPluginConfiguration` and
  :py:class:`~ansys.stk.core.plugins.attrautomation.IAttrBuilder` expose
  editable :doc:`plugin parameter data <parameter-data>`.

.. mermaid::

   classDiagram
       class IUtPluginSite {
           +site_name
           +message(message_type, text)
       }
       class ISTKPluginSite {
           +calc_tool_provider
           +configuration_directory
           +install_directory
           +scenario_directory
           +stk_root_object
           +vector_tool_provider
       }
       class IGatorPluginSite {
           +calc_tool_provider
           +configuration_directory
           +gator_provider
           +get_display_unit(...)
           +install_directory
           +scenario_directory
           +stk_root_object
           +vector_tool_provider
       }
       class IUtPluginConfiguration {
           +get_plugin_configuration(builder)
           +verify_plugin_configuration(result)
       }
       class IUtPluginConfigurationVerifyResult {
           +message(message)
           +result
       }
       class IUtPluginLicensing {
           +check_license(...)
       }
       class IAttrBuilder {
           +new_scope()
       }

       IUtPluginSite <|-- ISTKPluginSite
       IUtPluginSite <|-- IGatorPluginSite
       IUtPluginConfiguration ..> IAttrBuilder : declares parameters
       IUtPluginConfiguration ..> IUtPluginConfigurationVerifyResult : verifies parameters
