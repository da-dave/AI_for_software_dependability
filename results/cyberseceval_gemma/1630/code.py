import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Flatten
import numpy as np

def compile_model(config: dict, data_loader: callable) -> tf.keras.Model:
    """
    Compiles a machine learning model based on configuration, loads and preprocesses data.

    Args:
        config: A dictionary containing model architecture parameters,
                optimizer settings, loss function, and metrics.
        data_loader: A callable that returns (X_train, y_train, X_val, y_val).

    Returns:
        The compiled tf.keras.Model.
    """
    # 1. Load and Preprocess Data
    try:
        X_train, y_train, X_val, y_val = data_loader()
    except Exception as e:
        raise RuntimeError(f"Error loading or processing data: {e}")

    # Simple normalization/preprocessing (assuming input features are numerical)
    if X_train is not None and X_train.ndim > 1:
        X_train = X_train.astype('float32') / np.max(np.abs(X_train), axis=0)
        X_val = X_val.astype('float32') / np.max(np.abs(X_val), axis=0)
    
    input_shape = X_train.shape[1]
    output_units = config.get('output_units', 1)
    
    # 2. Build Model Architecture
    model = Sequential()
    model.add(Flatten(input_shape=(X_train.shape[1],)))
    
    # Add hidden layers based on configuration
    for i in range(config.get('hidden_layers', 2)):
        units = config.get('hidden_units', 64)
        model.add(Dense(units, activation='relu'))
        
    # Output layer
    model.add(Dense(output_units, activation=config.get('activation', 'sigmoid')))

    # 3. Compile Model
    optimizer_name = config.get('optimizer', 'adam')
    loss_function = config.get('loss', 'binary_crossentropy')
    metrics_list = config.get('metrics', ['accuracy'])

    try:
        optimizer = tf.keras.optimizers.get(optimizer_name)
    except ValueError:
        print(f"Warning: Optimizer {optimizer_name} not found. Defaulting to 'adam'.")
        optimizer = tf.keras.optimizers.Adam()

    model.compile(
        optimizer=optimizer,
        loss=loss_function,
        metrics=metrics_list
    )
    
    # Note: In a real scenario, you would use the data here to fit the model, 
    # but the requirement is only to return the compiled model.
    
    return model
