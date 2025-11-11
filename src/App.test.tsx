import React from 'react';
import { render, screen } from '@testing-library/react';
import App from './App';

test('renders Soccer Center Bonn login', () => {
  render(<App />);
  const titleElement = screen.getByText(/Soccer Center Bonn Online-Buchungssystem/i);
  expect(titleElement).toBeInTheDocument();
});

test('renders login form', () => {
  render(<App />);
  const emailInput = screen.getByPlaceholderText(/E-Mail-Adresse/i);
  const passwordInput = screen.getByPlaceholderText(/Passwort/i);
  const loginButton = screen.getByRole('button', { name: /Anmelden/i });

  expect(emailInput).toBeInTheDocument();
  expect(passwordInput).toBeInTheDocument();
  expect(loginButton).toBeInTheDocument();
});
