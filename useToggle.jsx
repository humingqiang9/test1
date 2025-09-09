import { useState } from 'react';

/**
 * A custom React hook for managing a boolean state.
 * 
 * @param {boolean} initialValue - The initial value for the boolean state.
 * @returns {Array} An array containing the current state value and a function to toggle it.
 */
const useToggle = (initialValue = false) => {
  const [value, setValue] = useState(initialValue);

  const toggleValue = () => {
    setValue(prevValue => !prevValue);
  };

  return [value, toggleValue];
};

export default useToggle;