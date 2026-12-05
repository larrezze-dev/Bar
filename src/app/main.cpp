#include <QApplication>

#include "main_window.hpp"

int main(int argc, char* argv[]) {
    QApplication app(argc, argv);
    QApplication::setApplicationName(QStringLiteral("Bar"));
    QApplication::setOrganizationName(QStringLiteral("Bar"));

    bar::app::MainWindow window;
    window.show();
    return QApplication::exec();
}
