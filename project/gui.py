import lvgl as lv
import travel_fetcher as tf
import network

MAX_RESULTS = 4      #temporarily

VERSION = "V3.14"

class GUI:
    'Builds and handles all screens on the display'
    def __init__(self, karlskrona_json):
        self.row_cells = []
        self.stop_buttons = []
    
        self.transport_types = ("ALL", "BUS", "TRAIN", "BOAT")

        self.default_settings = {
            "dark_mode":False,
            "selected_stop":"Karlskrona centralstation",
            "transport_mode":"ALL"
            }
    
        d = self.default_settings
        self.dark = d["dark_mode"]
        self.selected_stop = d["selected_stop"]
        self.selected_type = self.transport_types.index(d["transport_mode"])

        self.karlskrona_stops = karlskrona_json
        self.stops = list(karlskrona_json)

        self.tf = tf.TravelFetcher()
        self.departures = []
        self.fetch = self.fetch_live
        self.live_status = 'Waiting'
        self.refresh_timer = lv.timer_create(self.on_timer, 60000, None)

        self.last_error = ''

        self.themed_labels = []
        self.themed_lines = []
        self.first_screen()
        self.second_screen()
        self.third_screen()
        
    def text_colour(self):                                             # combine with .themed
        'White text in dark mode, black text in light mode'
        return 0xFFFFFF if self.dark else 0x000000

    def themed(self, label):
        'Gives a label the current text colour and remembers it for the dark mode button'
        label.set_style_text_color(lv.color_hex(self.text_colour()), 0)
        self.themed_labels.append(label)
        return label

    def make_label(self, parent, text, y_offset):     # add *font if neccessary, replace y_offset with *x,*y
        'Creates a centered text label'
        label = lv.label(parent)
        label.set_text(text)
        label.set_style_text_font(lv.font_montserrat_28, 0)
        self.themed(label)
        label.align(lv.ALIGN.TOP_MID, 0, y_offset)

        return label
    def _make_label(self, 
        parent = None, 
        text: str = '', 
        align: tuple = (lv.ALIGN.CENTER, 0, 0),
        font: tuple = (lv.font_montserrat_28, 0),
        themed: bool =True,
        color = None
    ):
        # parent = self.current_tile if parent is None and self.current_tile is not None else parent
        label = lv.label(parent)
        label.set_text(text)
        label.set_style_text_font(*font)
        if color is not None:
            label.set_style_text_color(color, 0)

        elif themed:
            self.themed(label)
        label.align(*align)
        return label

    def make_button(self, 
        parent, 
        event,
        size=(50,50),
        text=None,
        btn_align=(lv.ALIGN.TOP_LEFT,0,0),
        lbl_align=(lv.ALIGN.CENTER,0,0),
        lbl_font=(lv.font_montserrat_28,0),
        themed=False
    ):
        btn = lv.button(parent)
        btn.set_size(*size)
        btn.align(*btn_align)
        btn.add_event_cb(event, lv.EVENT.CLICKED, None)
        if text is not None:
            label= self._make_label(btn, text, lbl_align, lbl_font, themed)
            # label = lv.label(btn)                           ###### replace with make_label
            # label.set_text(text)
            # label.set_style_text_font(*lbl_font)
            # label.align(*lbl_align)
        return btn

    def make_divider(self, parent, y_offset, width=560):
        'Draws a thin horizontal line'
        line = lv.obj(parent)
        line.set_size(width, 2)
        line.set_style_bg_color(lv.color_hex(self.text_colour()), 0)
        self.themed_lines.append(line)
        line.set_style_bg_opa(lv.OPA.COVER, 0)
        line.set_style_border_width(0, 0)
        line.set_style_radius(0, 0)
        line.align(lv.ALIGN.TOP_MID, 0, y_offset)

        return line

    def add_cell(self, text, x, y, color=None, track=False):
        'Adds one text cell to the departure screen (color=None follows dark/light mode)'
        cell = lv.label(self.tile2)                                             # replace with make_label
        cell.set_text(text)
        cell.set_style_text_font(lv.font_montserrat_28, 0)
        cell.align(lv.ALIGN.TOP_LEFT, x, y)
        if color is None:
            cell.set_style_text_color(lv.color_hex(self.text_colour()), 0)
            if not track:
                self.themed_labels.append(cell)
        else:
            cell.set_style_text_color(lv.color_hex(color), 0)
        if track:
            self.row_cells.append(cell)

    def add_setting_icon(self):
        'Adding a setting icon'
        self.settings_btn = self.make_button(
            parent=self.tile2,
            event=self.on_settings_clicked,
            size=(50, 50),
            btn_align=(lv.ALIGN.TOP_RIGHT, -10, 5),
        )
        # self.settings_btn = lv.button(self.tile2)                              # replace with *make_button
        # self.settings_btn.set_size(50, 50)
        # self.settings_btn.align(lv.ALIGN.TOP_RIGHT, -10, 5)
        # self.settings_btn.add_event_cb(self.on_settings_clicked, lv.EVENT.CLICKED, None)

        gear = self._make_label(
            parent=self.settings_btn,
            text=lv.SYMBOL.SETTINGS,
            themed=False
        )
        # gear = lv.label(self.settings_btn)                                     # replace with make_label
        # gear.set_text(lv.SYMBOL.SETTINGS)
        # gear.set_style_text_font(lv.font_montserrat_28, 0)
        # gear.center()
    
        gear.update_layout()
        gear.set_style_transform_pivot_x(gear.get_width() // 2, 0)
        gear.set_style_transform_pivot_y(gear.get_height() // 2, 0)
        gear.set_style_transform_scale(380, 0)
    
    def drop_down(self):
        'Creating drop down'
        heading = self._make_label(
            parent=self.tile3,
            text='Transport type',
            align=(lv.ALIGN.TOP_LEFT, 390, 72),
            themed=True
        )
        # heading = lv.label(self.tile3)                                          # replace with make_label
        # heading.set_text('Transport type')
        # heading.set_style_text_font(lv.font_montserrat_28, 0)
        # self.themed(heading)
        # heading.align(lv.ALIGN.TOP_LEFT, 390, 72)

        self.type_dropdown = lv.dropdown(self.tile3)
        self.type_dropdown.set_options('\n'.join(self.transport_types))
        self.type_dropdown.set_selected(self.selected_type)
        self.type_dropdown.set_width(190)
        self.type_dropdown.align(lv.ALIGN.TOP_LEFT, 390, 105)
        self.type_dropdown.add_event_cb(
            self.on_type_changed, lv.EVENT.VALUE_CHANGED, None)

    def on_type_changed(self, _event):
        'Remembers the transport type picked in the dropdown'
        self.selected_type = self.type_dropdown.get_selected()
        self.draw_rows()

    def save_button(self):
        'Creating save button'   
        save = self.make_button(
            parent=self.tile3,
            event=self.saving_settings,
            size=(190, 50),
            text='Save default',
            btn_align=(lv.ALIGN.TOP_LEFT, 390, 330)
        )
        # save = lv.button(self.tile3)                                # replace with *make_button
        # save.set_size(190, 50)
        # save.align(lv.ALIGN.TOP_LEFT, 390, 330)
        # save.add_event_cb(self.saving_settings, lv.EVENT.CLICKED, None)

        # save_label = lv.label(save)
        # save_label.set_text('Save default')
        # save_label.center()

        self.status_label = self._make_label(
            parent=self.tile3,
            align=(lv.ALIGN.TOP_LEFT, 390, 390),
            themed=True
        )
        # self.status_label = lv.label(self.tile3)                        # replace with make_label
        # self.status_label.set_text('')
        # self.status_label.set_style_text_font(lv.font_montserrat_28, 0)
        # self.themed(self.status_label)
        # self.status_label.align(lv.ALIGN.TOP_LEFT, 390, 390)

    def saving_settings(self, _event):
        'Saving current settings'
        self.default_settings = {
        "selected_stop": self.selected_stop,
        "transport_mode": self.transport_types[self.selected_type],
        "dark_mode": self.dark,
        }
        ok = True
        self.status_label.set_text('Saved' if ok else 'Save failed')

    def reset_settings(self):
        'Resetting settings back to default'
        d = self.default_settings
        self.selected_stop = d["selected_stop"]
        self.selected_type = self.transport_types.index(d["transport_mode"])
        self.type_dropdown.set_selected(self.selected_type)
        
        if d["dark_mode"] != self.dark:
            self.on_dark_mode_clicked(None)      # flips the theme (it also redraws the rows)

        self.search_box.set_text('')
        others = [n for n in self.stops if n != self.selected_stop]
        self.show_stops([self.selected_stop] + others)
        
        self.departures=[]
        self.refresh_departures()

        # self.draw_rows()
        self.status_label.set_text('Restored')

    def build_restore_button(self):
        'Adds a button that restore the saved dafault settings'
        restore = self.make_button(
            parent=self.tile3,
            event=self.on_restore_clicked,
            text='Restore',
            size=(190, 50),
            btn_align=(lv.ALIGN.TOP_LEFT, 390, 270)
        )
        # restore = lv.button(self.tile3)                                     # replace with *make_button
        # restore.set_size(190, 50)
        # restore.align(lv.ALIGN.TOP_LEFT, 390, 270)
        # restore.add_event_cb(self.on_restore_clicked, lv.EVENT.CLICKED, None)
        # label = lv.label(restore)
        # label.set_text('Restore')
        # label.center()

    def on_restore_clicked(self, _event):
        'Runs the restore when the button is tapped'
        self.reset_settings()

    def build_dark_mode_button(self):
        'Adds a button on the settings screen that switches between dark and light mode'
        button = self.make_button(
            parent=self.tile3,
            event=self.on_dark_mode_clicked,
            size=(190, 50),
            btn_align=(lv.ALIGN.TOP_LEFT, 390, 210),
        )
        # button = lv.button(self.tile3)                                              # replace with *make_button
        # button.set_size(190, 50)
        # button.align(lv.ALIGN.TOP_LEFT, 390, 210)
        # button.add_event_cb(self.on_dark_mode_clicked, lv.EVENT.CLICKED, None)
        self.dark_mode_label = self._make_label(
            parent=button,
            text='Dark mode',
            themed=False
        )
        # lv.label(button)                                     # replace with make_label
        # self.dark_mode_label.set_text('Dark mode')
        # self.dark_mode_label.center()

    def on_dark_mode_clicked(self, _event):
        'Flips between black background/white text and white background/black text'
        self.dark = not self.dark
        background = lv.color_hex(0x000000 if self.dark else 0xFFFFFF)
        text = lv.color_hex(self.text_colour())

        for screen in (self.tileview, self.tile1, self.tile2, self.tile3):
            screen.set_style_bg_color(background, 0)
        for label in self.themed_labels:
            label.set_style_text_color(text, 0)
        for line in self.themed_lines:
            line.set_style_bg_color(text, 0)

        self.dark_mode_label.set_text('Light mode' if self.dark else 'Dark mode')
        self.draw_rows()

    def on_settings_clicked(self, _event):
        'Slides to the settings screen'
        self.tileview.set_tile(self.tile3, True)

    def draw_rows(self):
        'Redraws the departure rows for the selected stop and transport type'
        for cell in self.row_cells:
            cell.delete()
        self.row_cells = []

        name = self.selected_stop
        self.board_title.set_text(name) ####
        wanted = self.transport_types[self.selected_type]
        
        ### filter unwanted types
        rows = [r for r in self.departures
                if wanted == 'ALL' or r["transport_mode"] == wanted]

        if not rows:
            self.add_cell('No departures', 20, 118, track=True)
        for row, departure in enumerate(rows[:5]):
            y = 118 + row * 52
            status = "Canceled" if departure["canceled"] else "On time"
            status_color = None if status == 'On time' else 0xCC0000
            
            dep_time = departure["departure_time"][-8:-3]
            line = departure["line"] or "-"
            dest = departure["route_direction"] or ""
            
            self.add_cell(dep_time, 20, y, track=True)
            self.add_cell(line, 130, y, track=True)
            dest = dest[:12]+"..." if len(dest)>=12 else dest
            self.add_cell(self.to_ascii(dest), 230, y, track=True)
            self.add_cell(status, 470, y, status_color, track=True)

   
    def show_stops(self, matches: list):
        'Replace the stop button on tile 3 with one button per given stop'
        for _name, button in self.stop_buttons:
            button.delete()
        self.stop_buttons = []

        for row, name in enumerate(matches[:MAX_RESULTS]):
            button = self.make_button(
                parent=self.tile3,
                text=name,
                event=lambda _event, n=name: self.on_stop_clicked(n),
                size=(340, 46),
                btn_align=(lv.ALIGN.TOP_LEFT, 20, 125 + row * 52),
                lbl_align=(lv.ALIGN.LEFT_MID, 5, 0),
                lbl_font=(lv.font_montserrat_20, 0)

            )
            self.stop_buttons.append((name, button))
        self.highlight_stop()

    def highlight_stop(self):
        'Colours the selcted stop green and others grey'
        for name, button in self.stop_buttons:
            colour = 0x1B5E20 if name == self.selected_stop else 0x7A869A
            button.set_style_bg_color(lv.color_hex(colour), 0)

    def on_stop_clicked(self, name):
        self.selected_stop = name
        self.highlight_stop()
        self.departures = []
        self.refresh_departures()

    def fetch_live(self, name):
        'List of departure tuples for a stop name, or None if it fails'
        try:
            return self.tf.departures(self.karlskrona_stops[name])
        except Exception as e:
            print('fetch failed:', e)
            self.last_error = str(e)
            return None
        
    @staticmethod
    def to_ascii(text):
        'Plain-letter version of a name, so å/ä/ö can be searched as a/a/o'
        table = {"å": "a", "ä": "a", "ö": "o", "ø":"o", "Å": "A", "Ä": "A", "Ö": "O", "Ø": "O","Æ": "AE" }
        return ''.join(table.get(ch, ch) for ch in text)

    def build_search(self):
        'Adds a seach box, results list and keyboard on tile 3'
        self.search_box = lv.textarea(self.tile3)
        self.search_box.set_one_line(True)
        self.search_box.set_placeholder_text('Search stops')
        self.search_box.set_size(340, 46)
        self.search_box.align(lv.ALIGN.TOP_LEFT, 20, 72)
        self.search_box.add_event_cb(self.on_search_changed, lv.EVENT.VALUE_CHANGED, None)
        self.search_box.add_event_cb(self.on_search_focused, lv.EVENT.FOCUSED, None)

        self.keyboard = lv.keyboard(self.tile3)
        self.keyboard.set_textarea(self.search_box)
        self.keyboard.add_flag(lv.obj.FLAG.HIDDEN)
        self.keyboard.add_event_cb(self.on_keyboard_done, lv.EVENT.READY, None)
        self.keyboard.add_event_cb(self.on_keyboard_done, lv.EVENT.CANCEL, None)

        self.show_stops(self.stops)

    def on_search_changed(self, _event):
        'Shows the stops whose name contains the typed text'
        matches = self.nearest_match(self.stops, self.search_box.get_text())
        self.show_stops(matches)
        self.keyboard.move_foreground()
    
    @staticmethod
    def nearest_match(lst: list, query: str):
        q = query.lower()
        while True:
            starts = [n for n in lst if n.lower().startswith(q)]
            contains = [n for n in lst if q in n.lower() and n not in starts]
            matches = starts + contains
            if matches or len(q) <= 1:
                return matches 
            q = q[:-1]

    def on_search_focused(self, _event):
        'Opens the keyboard when the search box is tapped'
        self.keyboard.remove_flag(lv.obj.FLAG.HIDDEN)
        self.keyboard.move_foreground()                          

    def on_keyboard_done(self, _event):
        'Hides the keyboard when the user taps the tick or close key'
        self.keyboard.add_flag(lv.obj.FLAG.HIDDEN)

    def build_refresh(self):                                
        'Adds the refresh button and a status line on departure screen'
        self.board_status = self._make_label(
            parent=self.tile2,
            align=(lv.ALIGN.TOP_LEFT, 20, 358),
            color=lv.color_hex(0xCC0000)
        )
        # self.board_status = lv.label(self.tile2)                       # replace with make_label
        # self.board_status.set_text('')
        # self.board_status.set_style_text_font(lv.font_montserrat_28, 0)
        # self.board_status.set_style_text_color(lv.color_hex(0xCC0000), 0)
        # self.board_status.align(lv.ALIGN.TOP_LEFT, 20, 358)
        button = self.make_button(
            parent=self.tile2,
            event=self.on_refresh_clicked,
            size=(150, 44),
            text='Refresh',
            btn_align=(lv.ALIGN.BOTTOM_RIGHT, -10, -6)
        )
        # button = lv.button(self.tile2)                                 # replace with *make_button
        # button.set_size(150, 44)
        # button.align(lv.ALIGN.BOTTOM_RIGHT, -10, -6)
        # button.add_event_cb(self.on_refresh_clicked, lv.EVENT.CLICKED, None)
        # label = lv.label(button)                                       # replace with make_label
        # label.set_text('Refresh')
        # label.center()

    def on_refresh_clicked(self, _event):
        'Runs a manual refresh when the button is pressed (please dont spam the button)'
        self.refresh_departures()

    def refresh_departures(self):
        'Fetches fresh departures for the selected stop and redraws the board'
        name = self.selected_stop
        if self.fetch is None:
            self.live_status = 'Demo data'
            self.board_status.set_text('')
        else:
            self.board_status.set_text('Loading')
            lv.refr_now(None)
            rows = self.fetch(name)
            if rows is None:
                self.live_status = 'Failure'
                # self.board_status.set_text('Update failed')
                self.board_status.set_text('Failed: ' + self.last_error[:28])
            else:
                self.departures = rows
                self.live_status = 'Looking good'
                self.board_status.set_text('')
        self.draw_rows()
        self.update_status()

    def build_status(self):
        'Adds the Wi-Fi live data status text on departure screen'
        self.wifi_label = self._make_label(
            parent=self.tile3,
            align=(lv.ALIGN.TOP_LEFT, 20, 350),
            themed=True
        )
        # self.wifi_label = lv.label(self.tile3)                                  # replace with make_label
        # self.wifi_label.set_style_text_font(lv.font_montserrat_28, 0)
        # self.themed(self.wifi_label)
        # self.wifi_label.align(lv.ALIGN.TOP_LEFT, 20, 350)
        self.live_label = self._make_label(
            parent=self.tile3,
            align=(lv.ALIGN.TOP_LEFT, 20, 385),
            themed=True
        )
        # self.live_label = lv.label(self.tile3)
        # self.live_label.set_style_text_font(lv.font_montserrat_28, 0)
        # self.themed(self.live_label)
        # self.live_label.align(lv.ALIGN.TOP_LEFT, 20, 385)

    def update_status(self):
        'Refreshes the Wi-Fi and live data text'
        connected = network.WLAN(network.STA_IF).isconnected()
        self.wifi_label.set_text('Wi-Fi ' + ('connected :D' if connected else 'not connected D:'))
        self.live_label.set_text('Live data ' + self.live_status)

    def on_timer(self, _timer):
        'Refreshes the departures automatically every 60 seconds'
        self.refresh_departures()
    
    def first_screen(self):                                     # replace much of this with *config 
        'Introduction screen'
        self.tileview = lv.tileview(lv.screen_active())
        self.tileview.set_size(600, 450)
        self.tileview.set_scrollbar_mode(lv.SCROLLBAR_MODE.OFF)
        self.tileview.set_style_bg_color(lv.color_hex(0xFFFFFF), 0)
        self.tileview.set_style_bg_opa(lv.OPA.COVER, 0)

        self.tile1 = self.tileview.add_tile(0, 0, lv.DIR.RIGHT)
        self.tile2 = self.tileview.add_tile(1, 0, lv.DIR.LEFT)
        self.tile3 = self.tileview.add_tile(2, 0, lv.DIR.LEFT)

        self.title_label = self.make_label(self.tile1, "Public Transport Information", 20)
        self.version_label = self.make_label(self.tile1, VERSION, 70)
        self.group_label = self.make_label(self.tile1, "Group 4", 110)
        self.names_label = self.make_label(self.tile1, "Albin Persson\nDaniel Ojog\nFelix Rudiger\nLucas Jonsson\nSimon Skoglund", 150)         #Unfortunally I can not find a way to write åäö :(

        self.tile1.set_style_bg_color(lv.color_hex(0xFFFFFF), 0)
        self.tile1.set_style_bg_opa(lv.OPA.COVER, 0)

    def second_screen(self):
        'Departure screen'
        self.tile2.set_style_bg_color(lv.color_hex(0xFFFFFF), 0)
        self.tile2.set_style_bg_opa(lv.OPA.COVER, 0)

        self.board_title = self._make_label(
            parent=self.tile2,
            text='Departures',
            align=(lv.ALIGN.TOP_MID, 0 , 15),
            themed=True
        )
        # self.board_title = lv.label(self.tile2)                         # replace with make_label
        # self.board_title.set_text('Departures')
        # self.board_title.set_style_text_font(lv.font_montserrat_28, 0)
        # self.themed(self.board_title)
        # self.board_title.align(lv.ALIGN.TOP_MID, 0 , 15)
        self.make_divider(self.tile2, 60)

        self.add_cell('Time', 20, 72)
        self.add_cell('Line', 130, 72)
        self.add_cell('Destination', 250, 72)
        self.add_cell('Status', 470, 72)
        self.make_divider(self.tile2, 107)

        self.draw_rows() ####

        self.make_divider(self.tile2, 395)
        self.add_cell('Data from Trafiklab.se', 20, 406)
        self.add_setting_icon()
        self.build_refresh()

    def third_screen(self):
        'Settings screen'
        self.tile3.set_style_bg_color(lv.color_hex(0xFFFFFF), 0)
        self.tile3.set_style_bg_opa(lv.OPA.COVER, 0)
        self.build_search()
        self.drop_down()
        self.build_dark_mode_button()
        self.build_restore_button()
        self.save_button()
        self.build_status()
        self.update_status()
