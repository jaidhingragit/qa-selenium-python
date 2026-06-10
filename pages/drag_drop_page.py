from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from .base_page import BasePage


class DragDropPage(BasePage):
    PATH = "/drag_and_drop"

    _column_a = (By.ID, "column-a")
    _column_b = (By.ID, "column-b")
    _column_a_header = (By.CSS_SELECTOR, "#column-a header")
    _column_b_header = (By.CSS_SELECTOR, "#column-b header")

    def navigate(self):
        self.driver.get(self.base_url + self.PATH)

    def drag_and_drop(self):
        source = self.find_element(self._column_a)
        target = self.find_element(self._column_b)
        # Native HTML5 drag-and-drop via JS workaround for cross-browser reliability
        self.driver.execute_script(
            """
            function simulateDragDrop(src, tgt) {
                const dt = new DataTransfer();
                src.dispatchEvent(new DragEvent('dragstart', {bubbles: true, dataTransfer: dt}));
                tgt.dispatchEvent(new DragEvent('dragover',  {bubbles: true, dataTransfer: dt}));
                tgt.dispatchEvent(new DragEvent('drop',      {bubbles: true, dataTransfer: dt}));
                src.dispatchEvent(new DragEvent('dragend',   {bubbles: true, dataTransfer: dt}));
            }
            simulateDragDrop(arguments[0], arguments[1]);
            """,
            source,
            target,
        )

    def get_column_a_text(self):
        return self.get_text(self._column_a_header)

    def get_column_b_text(self):
        return self.get_text(self._column_b_header)
