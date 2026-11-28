// TypeScript types mirroring the backend Pydantic schemas.

export interface User {
  id: number;
  username: string;
  email: string;
  profile_image_url: string | null;
  created_at: string;
}

export interface Photo {
  id: number;
  image_url: string;
  caption: string | null;
  created_at: string;
  user_id: number;
}

export interface UserCreate {
  username: string;
  email: string;
  password: string;
}

export interface UserLogin {
  identifier: string;
  password: string;
}

export interface UserUpdate {
  username?: string;
  email?: string;
}
