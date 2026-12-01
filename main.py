from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.core.audio import SoundLoader
from kivy.uix.filechooser import FileChooserListView
from kivy.uix.popup import Popup
from kivy.uix.button import Button

class AudioPlayerRoot(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.sound = None

    def play_audio(self):
        if self.sound: self.sound.play()

    def pause_audio(self):
        if self.sound: self.sound.stop()

    def open_file(self):
        content = BoxLayout(orientation="vertical")
        filechooser = FileChooserListView(filters=["*.mp3", "*.wav", "*.ogg"])
        content.add_widget(filechooser)
        btn_layout = BoxLayout(size_hint_y=0.2)
        btn_select = Button(text="Выбрать")
        btn_cancel = Button(text="Отмена")
        btn_layout.add_widget(btn_select)
        btn_layout.add_widget(btn_cancel)
        content.add_widget(btn_layout)
        popup = Popup(title="Выбери аудиофайл", content=content, size_hint=(0.9, 0.9))
        def select_file(instance):
            if filechooser.selection:
                file_path = filechooser.selection[0]
                self.sound = SoundLoader.load(file_path)
                popup.dismiss()
        btn_select.bind(on_release=select_file)
        btn_cancel.bind(on_release=popup.dismiss)
        popup.open()

class PetronatallinApp(App):
    def build(self):
        self.title = "Petronatallin"
        return AudioPlayerRoot()

if __name__ == "__main__":
    PetronatallinApp().run()