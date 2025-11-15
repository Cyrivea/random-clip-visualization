import dearpygui.dearpygui as dpg

dpg.create_context()

with dpg.window(label="Primary Window", tag="main"):
    dpg.add_text("Hello, world")
    dpg.add_button(label="Save")
    dpg.add_input_text(label="string", default_value="Quick brown fox")
    dpg.add_slider_float(label="float", default_value=0.273, max_value=1)

dpg.set_primary_window("main", True)
dpg.setup_dearpygui()
dpg.create_viewport(title="Application Title", width=640, height=480)
dpg.show_viewport()
dpg.start_dearpygui()
dpg.destroy_context()
