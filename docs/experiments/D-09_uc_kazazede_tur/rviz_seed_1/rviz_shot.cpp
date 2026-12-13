// shot config.rviz out.png : opens RViz with the config, waits, saves what it has drawn
#include <QApplication>
#include <QTimer>
#include <ros/ros.h>
#include <rviz/visualization_frame.h>
#include <rviz/visualization_manager.h>
#include <rviz/render_panel.h>
#include <OgreRenderWindow.h>
int main(int c, char** v){
  QApplication app(c, v); ros::init(c, v, "me48b_rviz_shot");
  rviz::VisualizationFrame f; f.setApp(&app); f.initialize(QString(v[1])); f.show();
  QTimer::singleShot(15000, [&]{ auto w = f.getManager()->getRenderPanel()->getRenderWindow();
    w->update(); w->writeContentsToFile(v[2]); _exit(0); });
  return app.exec();
}
