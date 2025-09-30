import unreal

#print("This is unreal project")

#funclist = dir(unreal.Actor)

#for func in funclist: 
#    unreal.log(func)

#help(unreal.Actor.set_actor_transform)

assetPath = '/Game/StarterContent/Blueprints/Blueprint_CeilingLight.Blueprint_CeilingLight' # copy object path from content brouser in UE
bp_class = unreal.EditorAssetLibrary.load_blueprint_class(assetPath)

spawnedActor = unreal.EditorLevelLibrary.spawn_actor_from_class(
    bp_class, 
    unreal.Vector(0,0,0)
)

newPos = unreal.Vector(100,100,100)
spawnedActor.set_actor_location(newPos,False,False) #spawnedActor.set allows you to change world orientation of actor
 # shft alt A Toggle in and out so code is being read


#################

 def getMaterilByPath (path):

    material = unreal.EditorAssetLibrary.load_asset(path)

    if material:
        unreal.log(f"Material {path} was oaded successfully!")
    else:
        unreal.log(f"Material {path} wasn't found!")

    return material 



def createMaterialInstance(parent_mat, asset_name, asset_path):
    assetTools = unreal.AssetToolsHelpers.get_asset_tools()
    matFactory = unreal.MaterialInstanceConstantFactoryNew()
    asset = assetTools.create_asset(asset_name, asset_path,None, matFactory)

    #set parent
    #parent_mat = unreal.EditorAssetLibrary.load_asset(parent_mat_dir)
    unreal.MaterialEditingLibrary.set_material_intance_parent(asset,parent_mat)

    return asset

new_material_asset = createMaterialInstance("/Game/StarterContent/Materials/M_Water_Lake.M_Water_Lake", "python_Material", "Game/CustomAssets")



####################

def getSelectedAssets():
    return unreal.EditorUtilityLibrary.get_selected_assets() 

def getSelectedLevelActors():
    editorActorSubsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    actors = editorActorSubsystem.get_selected_level_actors()
    return actors

def getActorLable(actor):
    return actor.get_actor_lable()

print('Outliner Actor Selection',getSelectedLevelActors())

for actor in getSelectedLevelActors():
    print('Actor Name', getActorLable(actor))