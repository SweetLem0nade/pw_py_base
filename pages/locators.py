# Универсальные локаторы
class Locators:
    NOT_HIDDEN_NOT_DISABLED = '[@aria-hidden="false"][@aria-disabled="false"]'
    ARIA_DISABLED = '[@aria-disabled="true"]'
    ACTIVE_TABLIST = f'//*[@role="tablist"]{NOT_HIDDEN_NOT_DISABLED}'
    ACTIVE_TAB_EXPANDED_BOX = f'//*[@role="tabpanel"][@aria-expanded="true"]{NOT_HIDDEN_NOT_DISABLED}'
    DISABLED_TAB_EXPANDED_BOX = f'//*[@role="tabpanel"][@aria-expanded="true"]{ARIA_DISABLED}'
    ACTIVE_TAB_IN_TAB_EXPANDED_BOX = (
        f'//*[@role="tabpanel"][@aria-expanded="true"][@aria-multiselectable="true"]{NOT_HIDDEN_NOT_DISABLED}'
    )
    ACTIVE_DIALOG = f'//*[@role="dialog"][not(contains(@id,("ghost")))]{NOT_HIDDEN_NOT_DISABLED}'
    ACTIVE_DIALOG_BOX = f'//*[@role="dialog"]{NOT_HIDDEN_NOT_DISABLED}'
    ACTIVE_ALERT_DIALOG = f'//*[@role="alertdialog"]{NOT_HIDDEN_NOT_DISABLED}'
    ACTIVE_ALERT_DIALOG_BOX = f'//*[@role="dialog"]{NOT_HIDDEN_NOT_DISABLED}'
    ACTIVE_PROGRESS_BAR = f'//div[@role="progressbar"]{NOT_HIDDEN_NOT_DISABLED}'
    ACTIVE_BUTTON = f'//*[@role="button"]{NOT_HIDDEN_NOT_DISABLED}'
    ACTIVE_LISTBOX = f'//ul[@role="listbox"]{NOT_HIDDEN_NOT_DISABLED}'
    ACTIVE_CHECKBOX = f'//input[@type="checkbox"]{NOT_HIDDEN_NOT_DISABLED}'
    GRID_CHECK_COLUMN = f'//*[@class="x-grid-checkcolumn"][@role="button"]'
    ACTIVE_RADIO = f'//input[@type="radio"]{NOT_HIDDEN_NOT_DISABLED}'
    ACTIVE_TEXTAREA = f"//textarea{NOT_HIDDEN_NOT_DISABLED}"
    ACTIVE_INPUT = f"//input{NOT_HIDDEN_NOT_DISABLED}"
    ACTIVE_TAB_BUTTON = f'//a[@role="tab"]{NOT_HIDDEN_NOT_DISABLED}'
    LEFT_TREELIST = f'//*[contains(@class,"treelist-mainmenu")]'
    ACTIVE_RIGHT_MENU = f'//*[contains(@class,"panel etp-right-menu")][not(contains(@style,"display: none"))]'
    ACTIVE_MENU = f'//*[@role="menu"]{NOT_HIDDEN_NOT_DISABLED}'
    ACTIVE_TOOLBAR_HEADER_BOX = f'//*[@role="toolbar"][contains(@id,"app-header")]{NOT_HIDDEN_NOT_DISABLED}'
    ACTIVE_TOOLBAR_FOOTER_BOX = f'//*[@role="toolbar"][contains(@id,"sticky-toolbar")]{NOT_HIDDEN_NOT_DISABLED}'
    GRIDCELL = f'//td[@role="gridcell"]'
    COMBO_PICKER = f'//*[contains(@id,"picker")]'
    INPUT_FILE = f'//input[@type="file"]'
