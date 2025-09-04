import React from 'react';
import { render, screen } from '@testing-library/react';
import WelcomeComponent from './WelcomeComponent';

describe('WelcomeComponent', () => {
  test('renders welcome message', () => {
    render(<WelcomeComponent />);
    const welcomeElement = screen.getByText(/welcome/i);
    expect(welcomeElement).toBeInTheDocument();
  });

  test('renders h1 element', () => {
    render(<WelcomeComponent />);
    const headingElement = screen.getByRole('heading', { level: 1 });
    expect(headingElement).toBeInTheDocument();
  });
});