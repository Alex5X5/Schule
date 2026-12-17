import tkinter

from Programms.MDbMonitor.App.Services.DepartureService import DepartureService
from Programms.MDbMonitor.App.Services.LineService import LineService
from Programms.MDbMonitor.App.Services.LocationService import LocationService
from Programms.MDbMonitor.App.Services.StationService import StationService
from Programms.MDbMonitor.Frontend.MainWindow import MainWindow
from Programms.MDbMonitor.Shared.Configuration import Configuration
from Programms.MDbMonitor.libs.DependencyInjection import ServiceCollection

from Programms.MDbMonitor.Api.Services.ApiService import ApiService

from Programms.MDbMonitor.App.Mapping.DepartureMapper import DepartureMapper
from Programms.MDbMonitor.App.Mapping.LineMapper import LineMapper
from Programms.MDbMonitor.App.Mapping.LocationMapper import LocationMapper
from Programms.MDbMonitor.App.Mapping.StationMapper import StationMapper

from Programms.MDbMonitor.Frontend.ViewModels.DepartureTableModel import DepartureTableModel
from Programms.MDbMonitor.Frontend.ViewModels.HeaderModel import HeaderModel
from Programms.MDbMonitor.Frontend.ViewModels.MainViewModel import MainViewModel

collection = ServiceCollection()

collection.bind(Configuration).as_singleton()
collection.bind(LocationMapper)
collection.bind(LineMapper)
collection.bind(LocationMapper)
collection.bind(StationMapper)
collection.bind(DepartureMapper)

collection.bind(ApiService)
collection.bind(LineService)
collection.bind(LocationService)
collection.bind(StationService)
collection.bind(DepartureService)


collection.bind(DepartureTableModel)
collection.bind(MainViewModel)
collection.bind(HeaderModel)

window:MainWindow = MainWindow(collection)

#window.main_view = MainView(window, services)

#window.grid_rowconfigure(0, weight=1)
#window.grid_columnconfigure(0, weight=1)
#window.main_view.grid(column=0, row=0, sticky=tkinter.NSEW)
#api = services.get_service(ApiService)

#location = api.get_stations("Dresden Neu")[0]
#departures = api.get_departures(location)

#for departure in departures:
#    print(departure.line)

window.mainloop()