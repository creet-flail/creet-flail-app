from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput

class LaundryApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        title = Label(text='Creet & Flail', font_size=32, bold=True, size_hint_y=None, height=60)
        subtitle = Label(text='Laundry App - Wash, Dry, Fold & Deliver', font_size=16, size_hint_y=None, height=30)
        self.name_input = TextInput(hint_text='Your Name', multiline=False, size_hint_y=None, height=50)
        self.address_input = TextInput(hint_text='Pickup Address', multiline=False, size_hint_y=None, height=50)
        self.kilos_input = TextInput(hint_text='How many KG?', multiline=False, input_filter='int', size_hint_y=None, height=50)
        self.result = Label(text='', font_size=16)
        book_btn = Button(text='Book Pickup', size_hint_y=None, height=55, background_color=(0, 0.6, 0.8, 1))
        book_btn.bind(on_press=self.book)
        layout.add_widget(title)
        layout.add_widget(subtitle)
        layout.add_widget(self.name_input)
        layout.add_widget(self.address_input)
        layout.add_widget(self.kilos_input)
        layout.add_widget(book_btn)
        layout.add_widget(self.result)
        return layout

    def book(self, instance):
        name = self.name_input.text
        kilos = self.kilos_input.text
        if name and kilos:
            price = int(kilos) * 35
            self.result.text = f'Thanks {name}! {kilos}KG booked.\nTotal: R{price}\nWe will pickup soon.'
        else:
            self.result.text = 'Please fill name and KG.'

if __name__ == '__main__':
    LaundryApp().run()
