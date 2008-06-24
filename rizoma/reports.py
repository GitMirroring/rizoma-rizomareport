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

## sqlalchemy
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import create_engine, Table, Column, Integer, String, DateTime, MetaData, ForeignKey
from sqlalchemy.orm import sessionmaker

engine = create_engine('postgres://rizoma@localhost/rizoma_new?port=5434', echo=False)
Session = sessionmaker(bind=engine)
session = Session()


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


#### orm mapping

Base = declarative_base()
class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    rut = Column(Integer)
    dv = Column(String(1))
    usuario = Column(String(30))
    passwd = Column(String(400))
    nombre = Column(String(75))
    apell_p = Column(String(75))
    apell_m = Column(String(75))
    fecha_ingreso = Column(DateTime)

    def __init__(self):
        pass

    def __repr__(self):
        return "<User(%d, %d, '%s')>" % (self.id, self.rut, self.usuario)

class Venta (Base):
    __tablename__ = 'venta'

    id = Column(Integer, primary_key=True)
    monto = Column(Integer)
    fecha = Column(DateTime)
    maquina = Column(Integer)
    vendedor = Column(Integer)
    tipo_documento = Column(Integer)
    tipo_venta = Column(Integer)
    descuento = Column(Integer)
    id_documento = Column(Integer)
    canceled = Column(Boolean)

    def __init__ (self):
        pass

    def __repr__ (self):
        return "<Venta(%d)" % (self.id)

class VentaDetalle(Base):
    __tablename__ = "venta_detalle"

    id = Column(Integer, primary_key=True)
    id_venta = Column(Integer, ForeignKey('venta.id'))
    barcode = Column(Integer, ForeignKey('producto.barcode'))
    cantidad = Column(Float)
    precio = Column(Integer)
    fifo = Column(Integer)
    iva = Column(Integer)
    otros = Column(Integer)

    def __init__ (self):
        pass

    def __repr__ (self):
        return "VentaDetalle<%d>" % (self.id)

class Producto (Base):
    __tablename__ = "producto"

    barcode = Column(Integer, primary_key=True)
    codigo_corto = Column(String(10), unique=True)
    marca = Column(String(35))
    descripcion = Column(String(50))
    contenido = Column(String(10))
    unidad = Column(String(10))
    stock = Column(Float, default=0.0)
    precio = Column(Integer)
    costo_promedio = Column(Integer)
    vendidos = Column(Float)
    impuestos = Column(Boolean)
    otros = Column(Integer)
    familia = Column(Integer)
    perecibles = Column(Boolean)
    stock_min = Column(Float, default=0.0)
    margen_promedio = Column(Float, default=0.0)
    fraccion = Column(Boolean, default=False)
    canje = Column(Boolean, default=False)
    stock_pro = Column(Float, default=0.0)
    tasa_canje = Column(Float, default=1.0)
    precio_mayor = Column(Integer)
    cantidad_mayor = Column(Integer)
    mayorista = Column(Boolean, default=False)

    def __init__ (self):
        pass

    def __repr__ (self):
        return "Product<%d, '%s'>" % (self.barcode, self.codigo_corto)




if __name__ == '__main__':
    aux = session.query(User).filter_by(nombre='Cesar').first()

    print aux
