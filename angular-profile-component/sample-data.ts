import { UserProfile } from './user-profile.component';

// Example user profile data
export const sampleUserProfile: UserProfile = {
  id: 1,
  name: 'Jane Smith',
  email: 'jane.smith@example.com',
  avatarUrl: 'https://example.com/avatar.jpg',
  bio: 'Software developer with a passion for creating beautiful and functional web applications.',
  joinDate: new Date('2022-01-15')
};

// Example user profile data without avatar
export const sampleUserProfileNoAvatar: UserProfile = {
  id: 2,
  name: 'John Doe',
  email: 'john.doe@example.com',
  bio: 'Designer and creative thinker focused on user experience.',
  joinDate: new Date('2021-11-03')
};