from abc import ABC, abstractmethod


class Button(ABC):

    @abstractmethod
    def click_button(self):
        pass

    def button_status(self):
        print("Button clicked")


class Radio_Button(Button):

    def click_button(self):
        print("Radio button clicked")



