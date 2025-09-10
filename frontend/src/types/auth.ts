export interface User {
  id: number;
  username: string;
  email: string;
  role: 'user' | 'admin';
  created_at: string;
}

export interface LoginRequest {
  username: string;
  password: string;
  role: 'user' | 'admin';
}

export interface LoginResponse {
  access_token: string;
  token_type: string;
  user: User;
}

export interface Employee {
  id: number;
  username: string;
  email: string;
  role: string;
  created_at: string;
  profile_data?: {
    first_name?: string;
    last_name?: string;
    department?: string;
    position?: string;
  };
}
