##
## sell_rank.py
## Login : <zeus@lunareja.lunareja>
## Started on  Mon Aug 25 14:53:33 2008 Jonathan Gonzalez V.
## $Id$
##
## Copyright (C) 2008 Jonathan Gonzalez V.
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
## Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA
##

import gtk
from rizoma import rizoma_db

class RankSell:
    def __init__ (self, list_store):
        list_store.clear()

        data = RizomaData ()
        rows = data.Execute ("select * from ranking_ventas ((now() - interval '1 month')::date, now()::date)")

        print rows
