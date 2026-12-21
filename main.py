from pumpkin_api import Plugin, context, metadata, logging, register_plugin


PluginMetadata = metadata.PluginMetadata


class MyPlugin(Plugin):
    def metadata(self) -> PluginMetadata:
        return PluginMetadata(
            name="my-plugin",
            version="1.0.0",
            authors=[
                "PrayoadMii"
            ],
            description="An Example Python Plugin!",
            dependencies=[],
            permissions=[]
        )

    def on_load(self, ctx: context.Context) -> None:
        logging.log(logging.Level.INFO, "Hello World!")


register_plugin(MyPlugin)