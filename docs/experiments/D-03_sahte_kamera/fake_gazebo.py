import rospy
from gazebo_msgs.srv import *
names=['tunnel','husky','victim_box_0']
def sp(r): names.append(r.model_name);print('SPAWN',r.model_name,round(r.initial_pose.position.x,3),round(r.initial_pose.position.y,3),flush=True);return SpawnModelResponse(True,'')
def de(r): names.remove(r.model_name);print('DELETE',r.model_name,flush=True);return DeleteModelResponse(True,'')
rospy.init_node('fake_gazebo');rospy.Service('/gazebo/spawn_sdf_model',SpawnModel,sp);rospy.Service('/gazebo/delete_model',DeleteModel,de)
rospy.Service('/gazebo/get_world_properties',GetWorldProperties,lambda r:GetWorldPropertiesResponse(0,names,True,True,''));rospy.spin()
