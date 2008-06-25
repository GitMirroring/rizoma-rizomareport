##
## reports.py
## Login : <freyes@yoda>
## Started on  Tue Jun  3 15:11:20 2008 Felipe Reyes
## $Id$
##
## Copyright (C) 2008 Rizoma Tecnologia Limitada <info@rizoma.cl>
## This program is free software; you can redistribute it and/or modify
## it under the terms of the GNU General Public License as published by
## the Free Software Foundation; either version 2 of the License, or
## (at your option) any later version.
##
## This program is distributed in the hope that it will be useful,
## but WITHOUT ANY WARRANTY; without even the implied warranty of
## MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
## GNU General Public License for more details.
##
## You should have received a copy of the GNU General Public License
## along with this program; if not, write to the Free Software
## Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA  02110-1301  USA
##

import logging
import gtk
import gtk.glade
import psycopg2

from pkg_resources import resource_filename

from rizoma.model import *

##
def start():
    MainWindow()

class MainWindow:
    def __init__(self):
        self.gladefile = resource_filename('rizoma.ui', 'rizoma-report.glade')

        self._wTree = gtk.glade.XML(self.gladefile)

        signals_dic = {"on_toolbtn_print_clicked":self._on_toolbtn_print_clicked}

        self._wTree.signal_autoconnect (signals_dic)

        self._wTree.get_widget("wnd_report").show_all()

        gtk.main()

    def _on_toolbtn_print_clicked (self):
        pass

class SalesRanking:
    """
    Create a new sales rank
    """

    def __init__(self, starts, ends):
        """
        Arguments:
        - `starts`:
        - `ends`:
        """
        self._starts = starts
        self._ends = ends

        try:
            conn = psycopg2.connect("dbname='template1' user='dbuser' host='localhost' password='dbpass'")
        except:
            print "I am unable to connect to the database"

        cur = conn.cursor()
        rows = cur.fetchall()



class Configuration(object):
    """
    """

    def __init__(self):
        """
        """
        self._path = None





if __name__ == '__main__':
    aux = session.query(User).filter_by(nombre='Cesar').first()

    print aux
