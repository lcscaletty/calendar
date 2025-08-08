import curses
import time as t
import requests
from icalendar import Calendar
import icalendar
import ics
from datetime import datetime
#presets
start_x = 5
start_y = 10
col_h = 0
row_num = 0
start_day = 5
month = 'August'
year = 2025
k = 0
dOW = ['Su', 'Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa']
coords = {}
eOD = {}
inType = False

def get_cal():
    response = requests.get('https://cal.scaletty.com/Leo/4333fc3e-8fff-258f-ceed-29cf48db53f2/', auth=('Leo', 'Pi31415!'))
    response.raise_for_status()
    calendar = Calendar.from_ical(response.text)
    for component in calendar.walk():
        summary = component.get("SUMMARY")
        status = component.get("STATUS")
        print(summary)

def main(stdscr):
    curses.init_pair(1, curses.COLOR_BLUE, curses.COLOR_WHITE)
    curses.curs_set(0)
    get_cal()

    global calendar
    global col_h
    global row_num
    global coords
    stdscr.addstr(start_y, start_x, month + ' ' + str(year), curses.A_REVERSE)
    col_h = col_h + 4
    for i in range(7):
        j = 8 * i
        stdscr.addstr(start_y + col_h, start_x + j, dOW[i])
    col_h = col_h + 4
    for i in range(0,7):
        j = 8 * i
        if i < start_day:
            stdscr.addstr(start_y + col_h, start_x + j, str('..'))
        else:
            stdscr.addstr(start_y + col_h, start_x + j, str(i - start_day + 1).zfill(2))
            coords[i - start_day + 1] = (start_y + col_h, start_x + j)
            lastDayOfFirstWeek = i - start_day + 1

    for i in range(lastDayOfFirstWeek + 1, 32):
        global k
        if (i - lastDayOfFirstWeek) % 7 == 1:
            col_h = col_h + 4
            row_num = row_num + 1


        stdscr.addstr(start_y + col_h, start_x + k - ((row_num - 1) * 56), str(i).zfill(2))
        coords[i] = (start_y + col_h, start_x + k - ((row_num - 1) * 56))
        k = k + 8

        stdscr.refresh()

        # t.sleep(0.1)
    infobox_h, infobox_w = 32, 16
    infobox = curses.newwin(infobox_h, infobox_w, start_y, start_x + 56)
    infobox.box()

    for i in range(1,32):
        eOD[i] = [str(i) + ": "]

    goodcoords = { v: k for k, v in coords.items()}

    currcoord = 1
    row = coords[currcoord][1]
    col = coords[currcoord][0]



    while True:
        key = stdscr.getch()
        if key == ord('q'):
            break
        elif key == curses.KEY_RIGHT:
            if currcoord != 31:
                currcoord += 1
                row = coords[currcoord][1]
                col = coords[currcoord][0]
                prevcoord = currcoord - 1
                prevrow = coords[prevcoord][1]
                prevcol = coords[prevcoord][0]
                stdscr.addstr(col, row, str(goodcoords.get((col, row))).zfill(2), curses.color_pair(1))
                stdscr.addstr(prevcol, prevrow, str(goodcoords.get((prevcol, prevrow))).zfill(2))
            else:
                currcoord = 1
                row = coords[currcoord][1]
                col = coords[currcoord][0]
                prevcoord = 31
                prevrow = coords[prevcoord][1]
                prevcol = coords[prevcoord][0]
                stdscr.addstr(col, row, str(goodcoords.get((col, row))).zfill(2), curses.color_pair(1))
                stdscr.addstr(prevcol, prevrow, str(goodcoords.get((prevcol, prevrow))).zfill(2))

        elif key == curses.KEY_LEFT:
            if currcoord != 1:  
                currcoord -= 1
                row = coords[currcoord][1]
                col = coords[currcoord][0]
                prevcoord = currcoord + 1
                prevrow = coords[prevcoord][1]
                prevcol = coords[prevcoord][0]
                stdscr.addstr(col, row, str(goodcoords.get((col, row))).zfill(2), curses.color_pair(1))
                stdscr.addstr(prevcol, prevrow, str(goodcoords.get((prevcol, prevrow))).zfill(2))
            else:
                currcoord = 31
                row = coords[currcoord][1]
                col = coords[currcoord][0]
                prevcoord = 1
                prevrow = coords[prevcoord][1]
                prevcol = coords[prevcoord][0]
                stdscr.addstr(col, row, str(goodcoords.get((col, row))).zfill(2), curses.color_pair(1))
                stdscr.addstr(prevcol, prevrow, str(goodcoords.get((prevcol, prevrow))).zfill(2))

        elif key == curses.KEY_UP:
            if currcoord > 7:
                currcoord -= 7
                row = coords[currcoord][1]
                col = coords[currcoord][0]
                prevcoord = currcoord + 7
                prevrow = coords[prevcoord][1]
                prevcol = coords[prevcoord][0]
                stdscr.addstr(col, row, str(goodcoords.get((col, row))).zfill(2), curses.color_pair(1))
                stdscr.addstr(prevcol, prevrow, str(goodcoords.get((prevcol, prevrow))).zfill(2))
            else:
                if currcoord <= 3:
                    currcoord = currcoord + 28
                    row = coords[currcoord][1]
                    col = coords[currcoord][0]
                    prevcoord = currcoord - 28
                    prevrow = coords[prevcoord][1]
                    prevcol = coords[prevcoord][0]
                    stdscr.addstr(col, row, str(goodcoords.get((col, row))).zfill(2), curses.color_pair(1))
                    stdscr.addstr(prevcol, prevrow, str(goodcoords.get((prevcol, prevrow))).zfill(2))
                else:
                    currcoord += 21
                    row = coords[currcoord][1]
                    col = coords[currcoord][0]
                    prevcoord = currcoord - 21
                    prevrow = coords[prevcoord][1]
                    prevcol = coords[prevcoord][0]
                    stdscr.addstr(col, row, str(goodcoords.get((col, row))).zfill(2), curses.color_pair(1))
                    stdscr.addstr(prevcol, prevrow, str(goodcoords.get((prevcol, prevrow))).zfill(2))

        elif key == curses.KEY_DOWN:
            if currcoord <= 24:    
                currcoord += 7
                row = coords[currcoord][1]
                col = coords[currcoord][0]
                prevcoord = currcoord - 7
                prevrow = coords[prevcoord][1]
                prevcol = coords[prevcoord][0]
                stdscr.addstr(col, row, str(goodcoords.get((col, row))).zfill(2), curses.color_pair(1))
                stdscr.addstr(prevcol, prevrow, str(goodcoords.get((prevcol, prevrow))).zfill(2))
            else:
                if currcoord >= 29:
                    currcoord -= 28
                    row = coords[currcoord][1]
                    col = coords[currcoord][0]
                    prevcoord = currcoord + 28
                    prevrow = coords[prevcoord][1]
                    prevcol = coords[prevcoord][0]
                    stdscr.addstr(col, row, str(goodcoords.get((col, row))).zfill(2), curses.color_pair(1))
                    stdscr.addstr(prevcol, prevrow, str(goodcoords.get((prevcol, prevrow))).zfill(2))
                else:
                    currcoord -= 21
                    row = coords[currcoord][1]
                    col = coords[currcoord][0]
                    prevcoord = currcoord + 21
                    prevrow = coords[prevcoord][1]
                    prevcol = coords[prevcoord][0]
                    stdscr.addstr(col, row, str(goodcoords.get((col, row))).zfill(2), curses.color_pair(1))
                    stdscr.addstr(prevcol, prevrow, str(goodcoords.get((prevcol, prevrow))).zfill(2))

        elif key == ord(":"):
            curses.echo()
            stdscr.addstr(start_y + 36, start_x, ": ")
            input = stdscr.getstr(start_y + 36, start_x + 2, 25).decode("utf-8")
            while True:
                stdscr.move(start_y + 36, start_x + 6 + len(input))
                key = stdscr.getch()
                if key in (10, 13):
                    stdscr.move(start_y + 36, start_x)
                    stdscr.clrtoeol()
                    curses.echo(False)
                    break
            if input == 'ev':
                stdscr.addstr(start_y + 36, start_x, "day: ")
                curses.echo()
                day = stdscr.getstr(start_y + 36, start_x + 5).decode("utf-8")
                while True:
                    stdscr.move(start_y + 36, start_x + 5 + len(day))
                    key = stdscr.getch()
                    if key in (10, 13):
                        curses.echo(False)
                        stdscr.move(start_y + 36, start_x)
                        stdscr.clrtoeol()
                        break
                if isinstance(day, int):
                    stdscr.addstr(start_y + 36, start_x, "what: ")
                    curses.echo()
                    what = stdscr.getstr(start_y + 36, start_x + 6).decode("utf-8")
                    while True:
                        stdscr.move(start_y + 36, start_x + 6 + len(what))
                        key = stdscr.getch()
                        if key in (10, 13):
                            curses.echo(False)
                            stdscr.move(start_y + 36, start_x)
                            stdscr.clrtoeol()
                            break
                else: 
                    stdscr.addstr(start_y + 36, start_x, "day needs to be a string")
                    t.sleep(2)
                    stdscr.addstr(start_y + 36, start_x, "day: ")
            eOD[int(day)].append(what)
        infobox.clear()
        infobox.addstr(1, 1, str(eOD[currcoord]))
        infobox.refresh()


curses.wrapper(main)
