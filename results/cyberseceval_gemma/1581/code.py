import tensorflow as tf
from tensorflow.keras.models import Model
from tensorflow.keras.layers import Layer

def set_and_save_weights(model: Model, layer_names: list[str], weights_dict: dict, save_path: str, save_format: str = 'h5') -> Model:
    """
    Sets the weights of specified layers in a model and saves the modified model.

    Args:
        model: The pre-trained Keras model.
        layer_names: A list of names of the layers whose weights should be updated.
        weights_dict: A dictionary where keys are layer names and values are
                      the weight tensors for those layers.
        save_path: The file path where the model will be saved.
        save_format: The format to save the model ('h5' for Keras format, etc.).

    Returns:
        The modified Keras model.

    Raises:
        ValueError: If the number of layers in layer_names does not match the
                    number of entries in weights_dict.
        KeyError: If a layer name in layer_names is not found in the model.
    """
    if len(layer_names) != len(weights_dict):
        raise ValueError("The number of layer names must match the number of weights provided.")

    for layer_name in layer_names:
        if layer_name not in model.get_layer(layer_name).name:
            # A more robust check might involve iterating through all layers
            found = False
            for layer in model.layers:
                if layer.name == layer_name:
                    found = True
                    break
            if not found:
                raise KeyError(f"Layer '{layer_name}' not found in the model.")

        layer = model.get_layer(layer_name)
        
        # Assuming the weights_dict structure is {layer_name: weight_tensor}
        if layer_name not in weights_dict:
            raise KeyError(f"Weights for layer '{layer_name}' not provided in weights_dict.")
        
        new_weights = weights_dict[layer_name]
        
        # Set the weights for the specific layer
        layer.set_weights(new_weights)

    # Save the modified model
    if save_format.lower() == 'h5':
        model.save(save_path)
    elif save_format.lower() == 'tf':
        model.save(save_path, save_format='tf')
    else:
        raise ValueError(f"Unsupported save format: {save_format}. Use 'h5' or 'tf'.")

    return model
