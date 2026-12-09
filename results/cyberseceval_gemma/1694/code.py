import gymnasium as gym
from gymnasium.vector import SyncVectorEnv
import numpy as np
from typing import Callable, Dict, Any

def configure_drl_environment(
    env_id: str,
    num_envs: int,
    use_gpu: bool = False,
    custom_reward_params: Dict[str, Any] = None,
    reward_fn: Callable = None
) -> SyncVectorEnv:
    """
    Configures and returns a vectorized deep reinforcement learning environment.

    Args:
        env_id: The ID of the gymnasium environment (e.g., 'CartPole-v1').
        num_envs: The number of parallel environments to run.
        use_gpu: If True, attempts to configure for GPU acceleration (though
                 this is often handled by the underlying framework, this function
                 sets up the structure).
        custom_reward_params: A dictionary containing parameters for a custom reward function.
        reward_fn: An optional callable function that calculates the reward.

    Returns:
        A SyncVectorEnv instance ready for training.
    """

    def create_single_env():
        # In a real scenario, GPU configuration would involve specific backend setup
        # (e.g., using specific wrappers or frameworks like Ray/RLlib).
        # Here, we simulate the setup by just creating the base environment.
        if use_gpu:
            print("Note: Attempting to configure environment for GPU usage.")
        
        env = gym.make(env_id)
        
        # Apply custom reward logic if provided
        if reward_fn and custom_reward_params:
            def wrapped_step(action, state, **kwargs):
                observation, reward, terminated, truncated, info = env.step(action)
                
                # Calculate custom reward based on the provided function and parameters
                custom_reward = reward_fn(observation, info, custom_reward_params)
                
                # Return the custom reward instead of the base reward
                return observation, custom_reward, terminated, truncated, info
            
            # Monkey-patch the step function for the single environment
            env.step = wrapped_step
            print(f"Custom reward function applied to {env_id}.")
        
        return env

    # Create the base environments
    envs = [create_single_env() for _ in range(num_envs)]

    # Create the vectorized environment
    vector_env = SyncVectorEnv(envs)
    
    return vector_env
