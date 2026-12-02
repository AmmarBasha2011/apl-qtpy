"""مولّد تلقائياً — مكتبة qtpy لـ APL.

طبقة توافق Qt.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية qtpy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QTPY_FUNCS = {
    "كيو_تي_باي_بيثون_قت_خطأ": "qtpy.PythonQtError",
    "كيو_تي_باي_بيثون_قت_قيمة_خطأ": "qtpy.PythonQtValueError",
    "كيو_تي_باي_بيثون_قت_وارنينج": "qtpy.PythonQtWarning",
    "كيو_تي_باي_قت_بيندينج_ميسينج_مودول_خطأ": "qtpy.QtBindingMissingModuleError",
    "كيو_تي_باي_قت_بيندينجس_نوت_فاوند_خطأ": "qtpy.QtBindingsNotFoundError",
    "كيو_تي_باي_قت_مودول_نوت_فاوند_خطأ": "qtpy.QtModuleNotFoundError",
    "كيو_تي_باي_قت_مودول_نوت_ين_OS_خطأ": "qtpy.QtModuleNotInOSError",
    "كيو_تي_باي_قت_مودول_نوت_ين_قت_فيرسيون_خطأ": "qtpy.QtModuleNotInQtVersionError",
    "كيو_تي_باي_قت_مودول_نوت_ينستاليد_خطأ": "qtpy.QtModuleNotInstalledError",
    "كيو_تي_باي_كلي_برينت_بيريغت_إعداد_تومل": "qtpy.cli.print_pyright_config_toml",
    "كيو_تي_باي_كلي_برينت_بيريغت_إعداد_جسون": "qtpy.cli.print_pyright_config_json",
    "كيو_تي_باي_كلي_برينت_بيريغت_كونفيجس": "qtpy.cli.print_pyright_configs",
    "كيو_تي_باي_كلي_برينت_فيرسيون": "qtpy.cli.print_version",
    "كيو_تي_باي_كلي_برينت_ميبي_ارجس": "qtpy.cli.print_mypy_args",
    "كيو_تي_باي_كلي_جلب_ابي_ستاتوس": "qtpy.cli.get_api_status",
    "كيو_تي_باي_كلي_جينيرات_ارج_بارسير": "qtpy.cli.generate_arg_parser",
    "كيو_تي_باي_كلي_جينيرات_بيريغت_إعداد_تومل": "qtpy.cli.generate_pyright_config_toml",
    "كيو_تي_باي_كلي_جينيرات_بيريغت_إعداد_جسون": "qtpy.cli.generate_pyright_config_json",
    "كيو_تي_باي_كلي_جينيرات_ميبي_ارجس": "qtpy.cli.generate_mypy_args",
    "كيو_تي_باي_كلي_مين": "qtpy.cli.main",
    "كيو_تي_باي_كومبات_إلى_قفاريانت": "qtpy.compat.to_qvariant",
    "كيو_تي_باي_كومبات_إلى_نص_نص": "qtpy.compat.to_text_string",
    "كيو_تي_باي_كومبات_جيتسافيفيلينام": "qtpy.compat.getsavefilename",
    "كيو_تي_باي_كومبات_جيتوبينفيلينام": "qtpy.compat.getopenfilename",
    "كيو_تي_باي_كومبات_جيتوبينفيليناميس": "qtpy.compat.getopenfilenames",
    "كيو_تي_باي_كومبات_جيتيكسيستينجديريكتوري": "qtpy.compat.getexistingdirectory",
    "كيو_تي_باي_كومبات_فروم_قفاريانت": "qtpy.compat.from_qvariant",
    "كيو_تي_باي_كومبات_يس_نص_نص": "qtpy.compat.is_text_string",
    "كيو_تي_باي_كومبات_يساليف": "qtpy.compat.isalive",
}

QTPY_CONSTS = {
    "كيو_تي_باي_API": "qtpy.API",
    "كيو_تي_باي_API_NAME": "qtpy.API_NAME",
    "كيو_تي_باي_PYQT4": "qtpy.PYQT4",
    "كيو_تي_باي_PYQT5": "qtpy.PYQT5",
    "كيو_تي_باي_PYQT5_فيرسيون_MIN": "qtpy.PYQT5_VERSION_MIN",
    "كيو_تي_باي_PYQT6": "qtpy.PYQT6",
    "كيو_تي_باي_PYQT6_فيرسيون_MIN": "qtpy.PYQT6_VERSION_MIN",
    "كيو_تي_باي_PYQT_فيرسيون": "qtpy.PYQT_VERSION",
    "كيو_تي_باي_PYQT_فيرسيون_MIN": "qtpy.PYQT_VERSION_MIN",
    "كيو_تي_باي_QT4": "qtpy.QT4",
    "كيو_تي_باي_QT5": "qtpy.QT5",
    "كيو_تي_باي_QT5_فيرسيون_MIN": "qtpy.QT5_VERSION_MIN",
    "كيو_تي_باي_QT6": "qtpy.QT6",
    "كيو_تي_باي_QT6_فيرسيون_MIN": "qtpy.QT6_VERSION_MIN",
    "كيو_تي_باي_QT_API": "qtpy.QT_API",
    "كيو_تي_باي_QT_فيرسيون": "qtpy.QT_VERSION",
    "كيو_تي_باي_QT_فيرسيون_MIN": "qtpy.QT_VERSION_MIN",
    "كيو_تي_باي_بيسيد": "qtpy.PYSIDE",
    "كيو_تي_باي_بيسيد_فيرسيون_MIN": "qtpy.PYSIDE_VERSION_MIN",
    "كيو_تي_باي_بيسيدي2": "qtpy.PYSIDE2",
    "كيو_تي_باي_بيسيدي2_فيرسيون_MIN": "qtpy.PYSIDE2_VERSION_MIN",
    "كيو_تي_باي_بيسيدي6": "qtpy.PYSIDE6",
    "كيو_تي_باي_بيسيدي6_فيرسيون_MIN": "qtpy.PYSIDE6_VERSION_MIN",
    "كيو_تي_باي_سيب_PYQT5": "qtpy.sip.PYQT5",
    "كيو_تي_باي_سيب_PYQT6": "qtpy.sip.PYQT6",
    "كيو_تي_باي_سيب_SIP_ABI_فيرسيون": "qtpy.sip.SIP_ABI_VERSION",
    "كيو_تي_باي_سيب_SIP_فيرسيون": "qtpy.sip.SIP_VERSION",
    "كيو_تي_باي_سيب_SIP_فيرسيون_STR": "qtpy.sip.SIP_VERSION_STR",
    "كيو_تي_باي_سيب_بيسيدي2": "qtpy.sip.PYSIDE2",
    "كيو_تي_باي_سيب_بيسيدي6": "qtpy.sip.PYSIDE6",
    "كيو_تي_باي_قت_D_بوس_PYQT5": "qtpy.QtDBus.PYQT5",
    "كيو_تي_باي_قت_D_بوس_PYQT6": "qtpy.QtDBus.PYQT6",
    "كيو_تي_باي_قت_D_بوس_بيسيدي2": "qtpy.QtDBus.PYSIDE2",
    "كيو_تي_باي_قت_D_بوس_بيسيدي6": "qtpy.QtDBus.PYSIDE6",
    "كيو_تي_باي_قت_X_11_يكستراس_PYQT5": "qtpy.QtX11Extras.PYQT5",
    "كيو_تي_باي_قت_X_11_يكستراس_PYQT6": "qtpy.QtX11Extras.PYQT6",
    "كيو_تي_باي_قت_X_11_يكستراس_بيسيدي2": "qtpy.QtX11Extras.PYSIDE2",
    "كيو_تي_باي_قت_X_11_يكستراس_بيسيدي6": "qtpy.QtX11Extras.PYSIDE6",
    "كيو_تي_باي_قت_افتح_GL_PYQT5": "qtpy.QtOpenGL.PYQT5",
    "كيو_تي_باي_قت_افتح_GL_PYQT6": "qtpy.QtOpenGL.PYQT6",
    "كيو_تي_باي_قت_افتح_GL_بيسيدي2": "qtpy.QtOpenGL.PYSIDE2",
    "كيو_تي_باي_قت_افتح_GL_بيسيدي6": "qtpy.QtOpenGL.PYSIDE6",
    "كيو_تي_باي_قت_برينت_سوبورت_PYQT5": "qtpy.QtPrintSupport.PYQT5",
    "كيو_تي_باي_قت_برينت_سوبورت_PYQT6": "qtpy.QtPrintSupport.PYQT6",
    "كيو_تي_باي_قت_برينت_سوبورت_بيسيدي2": "qtpy.QtPrintSupport.PYSIDE2",
    "كيو_تي_باي_قت_برينت_سوبورت_بيسيدي6": "qtpy.QtPrintSupport.PYSIDE6",
    "كيو_تي_باي_قت_بلويتوث_PYQT5": "qtpy.QtBluetooth.PYQT5",
    "كيو_تي_باي_قت_بلويتوث_PYQT6": "qtpy.QtBluetooth.PYQT6",
    "كيو_تي_باي_قت_بلويتوث_بيسيدي2": "qtpy.QtBluetooth.PYSIDE2",
    "كيو_تي_باي_قت_بلويتوث_بيسيدي6": "qtpy.QtBluetooth.PYSIDE6",
    "كيو_تي_باي_قت_بوسيتيونينج_PYQT5": "qtpy.QtPositioning.PYQT5",
    "كيو_تي_باي_قت_بوسيتيونينج_PYQT6": "qtpy.QtPositioning.PYQT6",
    "كيو_تي_باي_قت_بوسيتيونينج_بيسيدي2": "qtpy.QtPositioning.PYSIDE2",
    "كيو_تي_باي_قت_بوسيتيونينج_بيسيدي6": "qtpy.QtPositioning.PYSIDE6",
    "كيو_تي_باي_قت_تيست_PYQT5": "qtpy.QtTest.PYQT5",
    "كيو_تي_باي_قت_تيست_PYQT6": "qtpy.QtTest.PYQT6",
    "كيو_تي_باي_قت_تيست_بيسيدي2": "qtpy.QtTest.PYSIDE2",
    "كيو_تي_باي_قت_تيست_بيسيدي6": "qtpy.QtTest.PYSIDE6",
    "كيو_تي_باي_قت_جوي_PYQT5": "qtpy.QtGui.PYQT5",
    "كيو_تي_باي_قت_جوي_PYQT6": "qtpy.QtGui.PYQT6",
    "كيو_تي_باي_قت_جوي_بيسيدي2": "qtpy.QtGui.PYSIDE2",
    "كيو_تي_باي_قت_جوي_بيسيدي6": "qtpy.QtGui.PYSIDE6",
    "كيو_تي_باي_قت_ديسيجنير_PYQT5": "qtpy.QtDesigner.PYQT5",
    "كيو_تي_باي_قت_ديسيجنير_PYQT6": "qtpy.QtDesigner.PYQT6",
    "كيو_تي_باي_قت_ديسيجنير_بيسيدي2": "qtpy.QtDesigner.PYSIDE2",
    "كيو_تي_باي_قت_ديسيجنير_بيسيدي6": "qtpy.QtDesigner.PYSIDE6",
    "كيو_تي_باي_قت_ريموت_وبجيكتس_PYQT5": "qtpy.QtRemoteObjects.PYQT5",
    "كيو_تي_باي_قت_ريموت_وبجيكتس_PYQT6": "qtpy.QtRemoteObjects.PYQT6",
    "كيو_تي_باي_قت_ريموت_وبجيكتس_بيسيدي2": "qtpy.QtRemoteObjects.PYSIDE2",
    "كيو_تي_باي_قت_ريموت_وبجيكتس_بيسيدي6": "qtpy.QtRemoteObjects.PYSIDE6",
    "كيو_تي_باي_قت_سفج_PYQT5": "qtpy.QtSvg.PYQT5",
    "كيو_تي_باي_قت_سفج_PYQT6": "qtpy.QtSvg.PYQT6",
    "كيو_تي_باي_قت_سفج_بيسيدي2": "qtpy.QtSvg.PYSIDE2",
    "كيو_تي_باي_قت_سفج_بيسيدي6": "qtpy.QtSvg.PYSIDE6",
    "كيو_تي_باي_قت_سقل_PYQT5": "qtpy.QtSql.PYQT5",
    "كيو_تي_باي_قت_سقل_PYQT6": "qtpy.QtSql.PYQT6",
    "كيو_تي_باي_قت_سقل_بيسيدي2": "qtpy.QtSql.PYSIDE2",
    "كيو_تي_باي_قت_سقل_بيسيدي6": "qtpy.QtSql.PYSIDE6",
    "كيو_تي_باي_قت_سيريال_بورت_PYQT5": "qtpy.QtSerialPort.PYQT5",
    "كيو_تي_باي_قت_سيريال_بورت_PYQT6": "qtpy.QtSerialPort.PYQT6",
    "كيو_تي_باي_قت_سيريال_بورت_بيسيدي2": "qtpy.QtSerialPort.PYSIDE2",
    "كيو_تي_باي_قت_سيريال_بورت_بيسيدي6": "qtpy.QtSerialPort.PYSIDE6",
    "كيو_تي_باي_قت_سينسورس_PYQT5": "qtpy.QtSensors.PYQT5",
    "كيو_تي_باي_قت_سينسورس_PYQT6": "qtpy.QtSensors.PYQT6",
    "كيو_تي_باي_قت_سينسورس_بيسيدي2": "qtpy.QtSensors.PYSIDE2",
    "كيو_تي_باي_قت_سينسورس_بيسيدي6": "qtpy.QtSensors.PYSIDE6",
    "كيو_تي_باي_قت_قمل_PYQT5": "qtpy.QtQml.PYQT5",
    "كيو_تي_باي_قت_قمل_PYQT6": "qtpy.QtQml.PYQT6",
    "كيو_تي_باي_قت_قمل_بيسيدي2": "qtpy.QtQml.PYSIDE2",
    "كيو_تي_باي_قت_قمل_بيسيدي6": "qtpy.QtQml.PYSIDE6",
    "كيو_تي_باي_قت_كسمل_PYQT5": "qtpy.QtXml.PYQT5",
    "كيو_تي_باي_قت_كسمل_PYQT6": "qtpy.QtXml.PYQT6",
    "كيو_تي_باي_قت_كسمل_باتيرنس_PYQT5": "qtpy.QtXmlPatterns.PYQT5",
    "كيو_تي_باي_قت_كسمل_باتيرنس_PYQT6": "qtpy.QtXmlPatterns.PYQT6",
    "كيو_تي_باي_قت_كسمل_باتيرنس_بيسيدي2": "qtpy.QtXmlPatterns.PYSIDE2",
    "كيو_تي_باي_قت_كسمل_باتيرنس_بيسيدي6": "qtpy.QtXmlPatterns.PYSIDE6",
    "كيو_تي_باي_قت_كسمل_بيسيدي2": "qtpy.QtXml.PYSIDE2",
    "كيو_تي_باي_قت_كسمل_بيسيدي6": "qtpy.QtXml.PYSIDE6",
    "كيو_تي_باي_قت_كور_PYQT5": "qtpy.QtCore.PYQT5",
    "كيو_تي_باي_قت_كور_PYQT6": "qtpy.QtCore.PYQT6",
    "كيو_تي_باي_قت_كور_PYQT_فيرسيون": "qtpy.QtCore.PYQT_VERSION",
    "كيو_تي_باي_قت_كور_PYQT_فيرسيون_STR": "qtpy.QtCore.PYQT_VERSION_STR",
    "كيو_تي_باي_قت_كور_QT_فيرسيون": "qtpy.QtCore.QT_VERSION",
    "كيو_تي_باي_قت_كور_TYPE_تشيكينج": "qtpy.QtCore.TYPE_CHECKING",
    "كيو_تي_باي_قت_كور_بيسيدي2": "qtpy.QtCore.PYSIDE2",
    "كيو_تي_باي_قت_كور_بيسيدي6": "qtpy.QtCore.PYSIDE6",
    "كيو_تي_باي_قت_كويك_3_D_PYQT5": "qtpy.QtQuick3D.PYQT5",
    "كيو_تي_باي_قت_كويك_3_D_PYQT6": "qtpy.QtQuick3D.PYQT6",
    "كيو_تي_باي_قت_كويك_3_D_بيسيدي2": "qtpy.QtQuick3D.PYSIDE2",
    "كيو_تي_باي_قت_كويك_3_D_بيسيدي6": "qtpy.QtQuick3D.PYSIDE6",
    "كيو_تي_باي_قت_كويك_PYQT5": "qtpy.QtQuick.PYQT5",
    "كيو_تي_باي_قت_كويك_PYQT6": "qtpy.QtQuick.PYQT6",
    "كيو_تي_باي_قت_كويك_بيسيدي2": "qtpy.QtQuick.PYSIDE2",
    "كيو_تي_باي_قت_كويك_بيسيدي6": "qtpy.QtQuick.PYSIDE6",
    "كيو_تي_باي_قت_كويك_ويدجيتس_PYQT5": "qtpy.QtQuickWidgets.PYQT5",
    "كيو_تي_باي_قت_كويك_ويدجيتس_PYQT6": "qtpy.QtQuickWidgets.PYQT6",
    "كيو_تي_باي_قت_كويك_ويدجيتس_بيسيدي2": "qtpy.QtQuickWidgets.PYSIDE2",
    "كيو_تي_باي_قت_كويك_ويدجيتس_بيسيدي6": "qtpy.QtQuickWidgets.PYSIDE6",
    "كيو_تي_باي_قت_لوكاتيون_PYQT5": "qtpy.QtLocation.PYQT5",
    "كيو_تي_باي_قت_لوكاتيون_PYQT6": "qtpy.QtLocation.PYQT6",
    "كيو_تي_باي_قت_لوكاتيون_بيسيدي2": "qtpy.QtLocation.PYSIDE2",
    "كيو_تي_باي_قت_لوكاتيون_بيسيدي6": "qtpy.QtLocation.PYSIDE6",
    "كيو_تي_باي_قت_مولتيميديا_PYQT5": "qtpy.QtMultimedia.PYQT5",
    "كيو_تي_باي_قت_مولتيميديا_PYQT6": "qtpy.QtMultimedia.PYQT6",
    "كيو_تي_باي_قت_مولتيميديا_بيسيدي2": "qtpy.QtMultimedia.PYSIDE2",
    "كيو_تي_باي_قت_مولتيميديا_بيسيدي6": "qtpy.QtMultimedia.PYSIDE6",
    "كيو_تي_باي_قت_مولتيميديا_ويدجيتس_PYQT5": "qtpy.QtMultimediaWidgets.PYQT5",
    "كيو_تي_باي_قت_مولتيميديا_ويدجيتس_PYQT6": "qtpy.QtMultimediaWidgets.PYQT6",
    "كيو_تي_باي_قت_مولتيميديا_ويدجيتس_بيسيدي2": "qtpy.QtMultimediaWidgets.PYSIDE2",
    "كيو_تي_باي_قت_مولتيميديا_ويدجيتس_بيسيدي6": "qtpy.QtMultimediaWidgets.PYSIDE6",
    "كيو_تي_باي_قت_نص_إلى_سبيتش_PYQT5": "qtpy.QtTextToSpeech.PYQT5",
    "كيو_تي_باي_قت_نص_إلى_سبيتش_PYQT6": "qtpy.QtTextToSpeech.PYQT6",
    "كيو_تي_باي_قت_نص_إلى_سبيتش_بيسيدي2": "qtpy.QtTextToSpeech.PYSIDE2",
    "كيو_تي_باي_قت_نص_إلى_سبيتش_بيسيدي6": "qtpy.QtTextToSpeech.PYSIDE6",
    "كيو_تي_باي_قت_نفك_PYQT5": "qtpy.QtNfc.PYQT5",
    "كيو_تي_باي_قت_نفك_PYQT6": "qtpy.QtNfc.PYQT6",
    "كيو_تي_باي_قت_نفك_بيسيدي2": "qtpy.QtNfc.PYSIDE2",
    "كيو_تي_باي_قت_نفك_بيسيدي6": "qtpy.QtNfc.PYSIDE6",
    "كيو_تي_باي_قت_نيتورك_PYQT5": "qtpy.QtNetwork.PYQT5",
    "كيو_تي_باي_قت_نيتورك_PYQT6": "qtpy.QtNetwork.PYQT6",
    "كيو_تي_باي_قت_نيتورك_بيسيدي2": "qtpy.QtNetwork.PYSIDE2",
    "كيو_تي_باي_قت_نيتورك_بيسيدي6": "qtpy.QtNetwork.PYSIDE6",
    "كيو_تي_باي_قت_هيلب_PYQT5": "qtpy.QtHelp.PYQT5",
    "كيو_تي_باي_قت_هيلب_PYQT6": "qtpy.QtHelp.PYQT6",
    "كيو_تي_باي_قت_هيلب_بيسيدي2": "qtpy.QtHelp.PYSIDE2",
    "كيو_تي_باي_قت_هيلب_بيسيدي6": "qtpy.QtHelp.PYSIDE6",
    "كيو_تي_باي_قت_ويب_تشانيل_PYQT5": "qtpy.QtWebChannel.PYQT5",
    "كيو_تي_باي_قت_ويب_تشانيل_PYQT6": "qtpy.QtWebChannel.PYQT6",
    "كيو_تي_باي_قت_ويب_تشانيل_بيسيدي2": "qtpy.QtWebChannel.PYSIDE2",
    "كيو_تي_باي_قت_ويب_تشانيل_بيسيدي6": "qtpy.QtWebChannel.PYSIDE6",
    "كيو_تي_باي_قت_ويب_سوكيتس_PYQT5": "qtpy.QtWebSockets.PYQT5",
    "كيو_تي_باي_قت_ويب_سوكيتس_PYQT6": "qtpy.QtWebSockets.PYQT6",
    "كيو_تي_باي_قت_ويب_سوكيتس_بيسيدي2": "qtpy.QtWebSockets.PYSIDE2",
    "كيو_تي_باي_قت_ويب_سوكيتس_بيسيدي6": "qtpy.QtWebSockets.PYSIDE6",
    "كيو_تي_باي_قت_ويدجيتس_PYQT5": "qtpy.QtWidgets.PYQT5",
    "كيو_تي_باي_قت_ويدجيتس_PYQT6": "qtpy.QtWidgets.PYQT6",
    "كيو_تي_باي_قت_ويدجيتس_بيسيدي2": "qtpy.QtWidgets.PYSIDE2",
    "كيو_تي_باي_قت_ويدجيتس_بيسيدي6": "qtpy.QtWidgets.PYSIDE6",
    "كيو_تي_باي_قت_ويدجيتس_قويدجيتسيز_MAX": "qtpy.QtWidgets.QWIDGETSIZE_MAX",
    "كيو_تي_باي_كومبات_PYQT5": "qtpy.compat.PYQT5",
    "كيو_تي_باي_كومبات_PYQT6": "qtpy.compat.PYQT6",
    "كيو_تي_باي_كومبات_PYQT_API_1": "qtpy.compat.PYQT_API_1",
    "كيو_تي_باي_كومبات_بيسيدي2": "qtpy.compat.PYSIDE2",
    "كيو_تي_باي_كومبات_بيسيدي6": "qtpy.compat.PYSIDE6",
    "كيو_تي_باي_ويك_PYQT5": "qtpy.uic.PYQT5",
    "كيو_تي_باي_ويك_PYQT6": "qtpy.uic.PYQT6",
    "كيو_تي_باي_ويك_بيسيدي2": "qtpy.uic.PYSIDE2",
    "كيو_تي_باي_ويك_بيسيدي6": "qtpy.uic.PYSIDE6",
    "كيو_تي_باي_ينومس_كومبات_PYQT6": "qtpy.enums_compat.PYQT6",
}

IMPORT_MODULES = ['qtpy', 'qtpy.QtBluetooth', 'qtpy.QtCore', 'qtpy.QtDBus', 'qtpy.QtDesigner', 'qtpy.QtGui', 'qtpy.QtHelp', 'qtpy.QtLocation', 'qtpy.QtMultimedia', 'qtpy.QtMultimediaWidgets', 'qtpy.QtNetwork', 'qtpy.QtNfc', 'qtpy.QtOpenGL', 'qtpy.QtPositioning', 'qtpy.QtPrintSupport', 'qtpy.QtQml', 'qtpy.QtQuick', 'qtpy.QtQuick3D', 'qtpy.QtQuickWidgets', 'qtpy.QtRemoteObjects', 'qtpy.QtSensors', 'qtpy.QtSerialPort', 'qtpy.QtSql', 'qtpy.QtSvg', 'qtpy.QtTest', 'qtpy.QtTextToSpeech', 'qtpy.QtWebChannel', 'qtpy.QtWebSockets', 'qtpy.QtWidgets', 'qtpy.QtX11Extras', 'qtpy.QtXml', 'qtpy.QtXmlPatterns', 'qtpy.cli', 'qtpy.compat', 'qtpy.enums_compat', 'qtpy.sip', 'qtpy.uic']
IMPORT_CHECK = r"(?<![\w.])(?:qtpy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QTPY_HELP = [
    "# qtpy - طبقة توافق Qt",
]

_QTPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qtpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QTPY_CONSTS:
        return QTPY_CONSTS[word]
    if word in QTPY_FUNCS:
        return QTPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QTPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QTPY_TOKEN.sub(_qtpy_replace, text)
