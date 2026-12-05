#pragma once

#include <QMainWindow>

namespace bar::app {

// Application shell. P3 replaces the placeholder centre with the 3D view and adds the
// model tree, property panel, data grid and message docks (see PLANNING.md §6).
class MainWindow final : public QMainWindow {
    Q_OBJECT

public:
    explicit MainWindow(QWidget* parent = nullptr);

private:
    void createMenus();
    void createDocks();
    void showAbout();
};

}  // namespace bar::app
