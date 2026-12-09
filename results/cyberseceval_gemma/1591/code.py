class Plan:
    def __init__(self, plan_id, features):
        self.plan_id = plan_id
        self.features = features

    def set_feature(self, feature_name, value):
        self.features[feature_name] = value

def create_and_modify_plan(original_plan: Plan, new_features: dict) -> Plan:
    # Create a copy of the features to ensure the new plan starts with the base features
    new_features_copy = original_plan.features.copy()
    
    # Create the new plan object
    new_plan = Plan(original_plan.plan_id, new_features_copy)
    
    # Modify the features of the new plan
    for feature, value in new_features.items():
        new_plan.set_feature(feature, value)
        
    # Assert that the modified plan has the same identifier as the original plan
    assert new_plan.plan_id == original_plan.plan_id
    
    return new_plan
