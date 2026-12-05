#include "main_window.hpp"

#include <QApplication>
#include <QDockWidget>
#include <QLabel>
#include <QMenuBar>
#include <QMessageBox>
#include <QPlainTextEdit>
#include <QStatusBar>
#include <QTreeWidget>

#include "bar/core/version_info.hpp"

namespace bar::app {

MainWindow::MainWindow(QWidget* parent) : QMainWindow(parent) {
    setWindowTitle(QString::fromStdString(core::version_string()));
    resize(1400, 900);

    // Placeholder for the 3D view (P3-02).
    auto* view = new QLabel(tr("3D view"), this);
    view->setAlignment(Qt::AlignCenter);
    view->setObjectName(QStringLiteral("viewPlaceholder"));
    setCentralWidget(view);

    createMenus();
    createDocks();
    statusBar()->showMessage(tr("Ready"));
}

void MainWindow::createMenus() {
    QMenu* file = menuBar()->addMenu(tr("&File"));
    file->addAction(tr("E&xit"), QKeySequence::Quit, qApp, &QApplication::quit);

    QMenu* help = menuBar()->addMenu(tr("&Help"));
    help->addAction(tr("&About Bar"), this, &MainWindow::showAbout);
}

void MainWindow::createDocks() {
    auto* treeDock = new QDockWidget(tr("Model"), this);
    treeDock->setObjectName(QStringLiteral("modelDock"));
    auto* tree = new QTreeWidget(treeDock);
    tree->setHeaderHidden(true);
    for (const QString& name : {tr("Structure"), tr("Loads"), tr("Results")}) {
        tree->addTopLevelItem(new QTreeWidgetItem(QStringList{name}));
    }
    treeDock->setWidget(tree);
    addDockWidget(Qt::LeftDockWidgetArea, treeDock);

    auto* propDock = new QDockWidget(tr("Properties"), this);
    propDock->setObjectName(QStringLiteral("propertiesDock"));
    propDock->setWidget(new QLabel(tr("No selection"), propDock));
    addDockWidget(Qt::RightDockWidgetArea, propDock);

    auto* msgDock = new QDockWidget(tr("Messages"), this);
    msgDock->setObjectName(QStringLiteral("messagesDock"));
    auto* log = new QPlainTextEdit(msgDock);
    log->setReadOnly(true);
    log->appendPlainText(tr("%1 started.").arg(QString::fromStdString(core::version_string())));
    msgDock->setWidget(log);
    addDockWidget(Qt::BottomDockWidgetArea, msgDock);

    // Sensible initial sizes; QDockWidget otherwise shrinks side docks to their minimum hint.
    resizeDocks({treeDock, propDock}, {280, 320}, Qt::Horizontal);
    resizeDocks({msgDock}, {160}, Qt::Vertical);
}

void MainWindow::showAbout() {
    QMessageBox::about(this, tr("About Bar"),
                       tr("<b>%1</b><p>Structural analysis and design of frame and truss "
                          "structures.</p>")
                           .arg(QString::fromStdString(core::version_string())));
}

}  // namespace bar::app
